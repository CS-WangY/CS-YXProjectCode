<template>
  <div class="yxfilter">
    <el-row :key="FilterKey" :gutter="5">
      <el-col :span="ColSpan">
        <el-select v-model="FilterValue.Field" filterable placeholder="请选择" @change="methods_change">
          <el-option v-for="(item,index) in FieldList" :key="index" :label="item.label" :value="item.value" />
        </el-select>
      </el-col>
      <el-col :span="ColSpan">
        <el-select v-model="FilterValue.Condition" placeholder="请选择条件">
          <el-option label="等于" value="=" />
          <el-option label="不等于" value="<>" />
          <el-option label="大于" value=">" />
          <el-option label="大于等于" value=">=" />
          <el-option label="小于" value="<" />
          <el-option label="小于等于" value="<=" />
          <el-option label="包含" value="like" />
        </el-select>
      </el-col>
      <el-col :span="ColSpan">
        <yx-field v-model="FilterValue.Value" :editability="1" :field-info="FieldInfo" />
      </el-col>
      <el-col :span="Math.round(ColSpan/2)">
        <el-button type="primary" icon="el-icon-search" @click="SearchClick">查询</el-button>
      </el-col>
      <el-col :span="1">
        <el-button type="text" @click="methods_reset">重置</el-button>
      </el-col>
    </el-row>
  </div>
</template>

<script>
export default {
  name: 'YxFilter',
  props: {
    FieldList: {
      type: Array,
      default: () => []
    },
    ColSpan: {
      type: Number,
      default: 3
    }
  },
  data() {
    return {
      FilterKey: '',
      FilterValue: {
        Field: '',
        Condition: '',
        Value: ''
      },
      FieldInfo: {}
    }
  },
  created() {
    this.FilterValue.Field = this.FieldList[0].value
    this.FilterValue.Condition = '='
    this.methods_init(this.FilterValue.Field)
  },
  methods: {
    SearchClick() {
      this.$emit('SearchClick', this.FilterValue)
      console.log(JSON.stringify(this.FilterValue))
    },
    methods_init(e) {
      let index = this.FieldList.findIndex(x => x.value === e)
      index = index < 0 ? 0 : index
      const item = {}
      for (const i in this.FieldList[index]) {
        item[i] = this.FieldList[index][i]
      }
      this.FieldInfo = item
      this.FilterValue.Value = null
      this.methods_set_filterKey()
    },
    methods_reset() {
      this.FilterValue = {}
      this.FieldInfo = {}
      this.methods_set_filterKey()
    },
    methods_change(e) {
      this.methods_init(e)
    },
    methods_set_filterKey() {
      this.FilterKey = (new Date()).valueOf().toString()
    }
  }
}
</script>

<style>
  .yxfilter {
    /*margin: 5px;*/
    width: 100%;
    box-sizing: border-box;
    padding: 0 10px;
  }
</style>
