<template>
  <el-container>
    <el-header height="34px" style="padding: 0 ;">
      <el-row>
        <el-col :span="24" style="background-color: #fafcff;">
          <el-button class="noBorder" @click="handleDeleteRow()">删除行</el-button>
          <el-button class="noBorder" @click="handleNewRow()">新增行</el-button>
          <el-button class="noBorder" @click="handleDeleteAllRow()">全部删除</el-button>
          <slot name="Toolbar" />
        </el-col>
      </el-row>
    </el-header>
    <el-main style="padding: 0 ;display:flex;flex-direction:column;">
      <el-table
        :key="EditTableKey"
        ref="refTable"
        highlight-current-row
        :data="innerDataList"
        height="100%"
        style="width:100%;min-height:230px;"
        @current-change="CurrentChange"
        @selection-change="SelectionChange"
        @row-dblclick="RowDblclick"
      >
        <el-table-column v-if="AllowSelect" fixed type="selection" width="50" />
        <template>
          <template v-if="RowIndexProp&&RowIndexProp!==''">
            <el-table-column fixed :prop="RowIndexProp" label="序号" width="50" />
          </template>
          <template v-else>
            <el-table-column fixed label="序号" type="index" width="50" />
          </template></template>
        <template v-for="(item, key) in FieldList">
          <el-table-column v-if="item.display" :key="key" :label="item.label" :width="item.width">
            <template slot-scope="{row}">
              <yx-field :key="item.value+'_'+key" v-model="row[item.value]" :upper-strata-data="row" :field-info="item" />
            </template>
          </el-table-column>
        </template>
        <slot name="TableColumn" />
      </el-table>
    </el-main>
  </el-container>
</template>

<script>
export default {
  name: 'YxEditTable',
  props: {
    FieldList: {
      type: Array,
      default: () => []
    },
    AllowSelect: {
      type: Boolean,
      default: true
    },
    value: {
      type: Array,
      default: () => []
    },
    RowIndexProp: {
      type: String,
      default: ''
    }
  },
  data() {
    return {
      EditTableKey: '',
      innerDataList: this.value
    }
  },
  computed: {
    HandleOption() {
      return function(option, value) {
        const index = option.findIndex(x => x.value === value)
        if (index === -1) {
          return ''
        }
        return option[index].label
      }
    }
  },
  watch: {
    'innerDataList'(newVal, oldVal) {
      this.$emit('input', newVal)
    }
  },
  created() {
    this.RefreshEditTableKey()
  },
  methods: {
    RefreshEditTableKey() {
      this.EditTableKey = (new Date().valueOf().toString())
    },
    handleDeleteRow(row) {
      if (row) {
        this.innerDataList = this.innerDataList.filter(item => item !== row)
      } else {
        const selRow = this.$refs.refTable.selection
        this.innerDataList = this.innerDataList.filter(function(val) {
          return selRow.indexOf(val) === -1
        })
      }
      this.RefreshEditTableKey()
    },
    handleDeleteAllRow() {
      this.innerDataList = []
    },
    handleNewRow() {
      const _this = this
      let maxIndex = 0
      if (_this.RowIndexProp && _this.RowIndexProp !== '' && _this.innerDataList.length > 0) {
        maxIndex = Math.max.apply(Math, _this.innerDataList.map(item => {
          return item[_this.RowIndexProp]
        }))
      }

      _this.$emit('handleNewRow', val => {
        _this.innerDataList.push(val)
      }, maxIndex)
    },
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
    }
  }
}
</script>

<style>

</style>
