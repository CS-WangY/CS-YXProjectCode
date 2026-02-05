<template>
  <div style="height: 100%;width: 100%;display: flex;flex-direction: column;overflow: auto;">
    <slot name="FilterFront" />
    <yx-filter :field-list="BillInfo.Header" />
    <slot name="FilterAfter" />
    <div style="width:100%;flex:1;height:1%;">
      <template v-if="DataList && DataList.length>0">
        <el-table
          ref="refTable"
          :data="DataList"
          style="width:100%;"
          height="100%"
          @selection-change="SelectionChange"
          @row-dblclick="RowDblclick"
          @expand-change="rowExpand"
        >
          <el-table-column v-if="AllowSelect" type="selection" width="50" />
          <el-table-column v-if="BillInfo.Entity&&BillInfo.Entity.length>0" type="expand">
            <template slot-scope="scope">
              <!-- {{scope.row.Entry}} -->
              <el-table :data="scope.row.Entry" size="mini">
                <template v-for="(item, key) in BillInfo.Entity">
                  <template v-if="item.type=='select'||item.type=='basicdata'||item.type=='basicdata_properties'">
                    <el-table-column v-if="item.display" :key="key" :label="item.label" :width="item.width">
                      <template slot-scope="scope">
                        {{ HandleValue(scope.row,item) }}
                      </template>
                    </el-table-column>
                  </template>
                  <template v-else>
                    <el-table-column
                      v-if="item.display"
                      :key="key"
                      :prop="item.value"
                      :label="item.label"
                      :width="item.width"
                    />
                  </template>
                </template>
              </el-table>
            </template>
          </el-table-column>
          <el-table-column label="序号" type="index" width="50" />
          <template v-for="(item, key) in BillInfo.Header">
            <template v-if="item.type=='select'||item.type=='basicdata'||item.type=='basicdata_properties'">
              <el-table-column v-if="item.display" :key="key" :label="item.label" :width="item.width">
                <template slot-scope="scope">
                  {{ HandleValue(scope.row,item) }}
                </template>
              </el-table-column>
            </template>
            <template v-else>
              <el-table-column
                v-if="item.display"
                :key="key"
                :prop="item.value"
                :label="item.label"
                :width="item.width"
              />
            </template>

          </template>
          <slot name="TableColumn" />
        </el-table>
      </template>
      <template v-else>
        <el-empty :image-size="200" />
      </template>
    </div>
    <el-pagination
      :current-page="1"
      :page-sizes="[20, 100, 200, 300, 400]"
      :page-size="PageSize"
      :total="total"
      layout="total, sizes, prev, pager, next, jumper"
      @size-change="SizeChange"
      @current-change="CurrentChange"
    />
  </div>
</template>

<script>
export default {
  name: 'YxDataList',
  props: {
    AllowSelect: {
      type: Boolean,
      default: true
    },
    BillInfo: {
      type: Object,
      default: () => {}
    },
    DataList: {
      type: Array,
      default: () => []
    },
    PageSize: {
      type: Number,
      default: 10
    },
    total: {
      type: Number,
      default: 0
    }
  },
  computed: {
    HandleValue() {
      return function(row, info) {
        switch (info.type) {
          case 'select':
            return this.HandleOption(info.option, row[info.value])
          case 'basicdata':
            return this.HandleBasicData(row, info)
          case 'basicdata_properties':
            return this.HandleBasicDataProperties(row, info)
          default:
            return ''
        }
      }
    },
    HandleOption() {
      return function(option, value) {
        const index = option.findIndex(x => x.value === value)
        if (index === -1) {
          return ''
        }
        return option[index].label
      }
    },
    HandleBasicData() {
      return function(row, info) {
        const Properties = info.DisplayProperties ? info.DisplayProperties : 'FName'
        const val = row[info.data_packet_name]
        if (val) {
          return val[Properties]
        }
        return ''
      }
    },
    HandleBasicDataProperties() {
      return function(row, info) {
        const val = row[info.basic_data_packet_name]
        if (val) {
          return val[info.display_properties]
        }
        return ''
      }
    }
  },
  methods: {
    SelectionChange(val) {
      this.$emit('SelectionChange', val)
    },
    RowDblclick(val) {
      this.$emit('RowDblclick', val)
    },
    SizeChange(val) {
      this.$emit('SizeChange', val)
    },
    CurrentChange(val) {
      this.$emit('CurrentChange', val)
    },
    rowExpand(row, expandeRows) {
      console.log(JSON.stringify(row))
      console.log(JSON.stringify(expandeRows))
    },
    GetSelectedRows() {
      if (this.$refs.refTable) {
        return this.$refs.refTable.selection
      }
      return []
    }
  }
}
</script>

<style>
</style>
