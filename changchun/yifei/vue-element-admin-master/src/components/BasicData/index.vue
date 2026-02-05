<template>
  <div>
    <el-input v-model="inputText" :placeholder="computed_textPlaceholder" :disabled="disabled" @blur="methods_textBlur">
      <el-button
        slot="suffix"
        style="width: 40px;"
        type="text"
        icon="el-icon-search"
        @click.native="methods_textClick"
      />
    </el-input>
    <el-drawer
      :title="computed_drawerTitle"
      append-to-body
      :size="DrawerSize"
      :visible.sync="drawerVisible"
      @before-close="methods_handleClose"
    >
      <div style="width: 100%;height: 100%;display: flex;flex-direction: column;overflow: auto;">
        <yx-filter :field-list="FieldList" :col-span="5" />
        <template v-if="cacheData.DataList && cacheData.DataList.length>0">
          <el-table
            :data="cacheData.DataList"
            border
            style="flex: 1;height:1%;"
            height="100%"
            @row-dblclick="methods_selected"
          >
            <template v-for="(item, key) in FieldList">
              <el-table-column
                v-if="item.display"
                :key="key"
                :prop="item.value"
                :label="item.label"
                :width="item.Width"
              />
            </template>
            <el-table-column fixed="right" label="操作" width="100">
              <template slot-scope="scope">
                <el-button type="text" size="small" @click="methods_selected(scope.row)">选择</el-button>
              </template>
            </el-table-column>
          </el-table>
        </template>
        <template v-else>
          <el-empty :image-size="200" style="flex: 1;height:1%;" />
        </template>

        <el-pagination
          :current-page="cacheData.PageIndex"
          :page-sizes="[20, 100, 200, 300, 400]"
          :page-size="cacheData.PageSize"
          layout="total, sizes, prev, pager, next, jumper"
          :total="cacheData.RecordCount"
          @size-change="methods_handleSizeChange"
          @current-change="methods_handleCurrentChange"
        />
      </div>
    </el-drawer>
  </div>
</template>

<script>
export default {
  name: 'YxBasicData',
  props: {
    FieldList: {
      type: Array,
      default: () => []
    },
    value: {
      type: Number,
      default: 0
    },
    disabled: {
      type: Boolean,
      default: false
    },
    DisplayProperties: {
      type: String,
      default: 'FName'
    },
    DrawerSize: {
      type: String,
      default: '60%'
    },
    BasicDataName: {
      type: String,
      default: ''
    },
    UpperStrataData: {
      type: Object,
      default: () => {}
    },
    DataPacketName: {
      type: String
    },
    PrimaryKey: {
      type: String,
      default: 'FID'
    }
  },
  data() {
    return {
      drawerVisible: false,
      inputText: '',
      innerValue: 0,
      filterParameters: {
        FieldFilter: '',
        Condition: '',
        Filtervalue: '',
        FieldFilterStr: ''
      },
      selectedData: {},
      cacheData: {
        PageSize: 20,
        PageCount: 0,
        RecordCount: 0,
        PageIndex: 1,
        DataCount: 0,
        DataList: [{
          FName: '测试',
          FID: 1000,
          FCode: 'TEST'
        }]
      }
    }
  },
  computed: {
    computed_textPlaceholder() {
      if (!this.BasicDataName || this.BasicDataName === '') {
        return ''
      } else {
        return '请输入' + this.BasicDataName
      }
    },
    computed_drawerTitle() {
      if (!this.BasicDataName || this.BasicDataName === '') {
        return ''
      } else {
        return '请选择' + this.BasicDataName
      }
    }
  },
  created() {
    if (this.UpperStrataData) {
      const val = this.UpperStrataData[this.DataPacketName]
      if (val) {
        this.selectedData = val
        this.inputText = val[this.DisplayProperties]
        this.innerValue = val[this.PrimaryKey]
      }
    }
    // const val = this.RequestMethod()
    // console.log(JSON.stringify(val))
    // this.cacheData.DataList.push(val)
  },
  methods: {
    methods_textClick() {
      if (!this.disabled) {
        this.drawerVisible = true
      }
    },
    methods_textBlur() {
      if (this.inputText !== '') {
        this.inputText = this.selectedData[this.DisplayProperties]
      } else {
        this.selectedData = {}
        this.inputText = ''
        if (this.UpperStrataData) {
          this.$set(this.UpperStrataData, this.DataPacketName, null)
        }

        this.innerValue = 0
        this.$emit('input', this.innerValue)
      }
    },
    methods_handleClose(done) {
      this.drawerVisible = false
    },
    methods_selected(row) {
      this.drawerVisible = false
      this.selectedData = row
      this.inputText = this.selectedData[this.DisplayProperties]
      if (this.UpperStrataData) {
        this.$set(this.UpperStrataData, this.DataPacketName, row)
      }

      this.innerValue = row[this.PrimaryKey]
      this.$emit('input', this.innerValue)
    },
    methods_reset() {
      this.filterParameters.FieldFilter = ''
      this.filterParameters.Condition = ''
      this.filterParameters.Filtervalue = ''
      this.filterParameters.FieldFilterStr = ''
    },
    methods_search() {
      this.$emit('requestMethod', val => {

      })
    },
    methods_handleSizeChange(val) {

    },
    methods_handleCurrentChange(val) {

    }
  }
}
</script>
<style>
</style>
