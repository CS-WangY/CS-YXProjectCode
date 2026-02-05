<template>
  <el-container>
    <el-main>
      <div>
        <yx-report :condition-data="conditionData" :table="Table">
          <template v-slot:TableColumn>
            <div style="text-align: center;">
              <h1 v-if="conditionData[0].value">{{ title }}</h1>
            </div>
            <div style="width: 95%;text-align: right;">
              单位：KG
            </div>
          </template>
        </yx-report>
      </div>
    </el-main>
  </el-container>
</template>

<script>
export default {
  data() {
    return {
      title: '医疗废物应急处置纸质联单使用情况记录表',
      conditionData: [{
        label: '年度',
        value: '',
        type: 'year',
        labelshow: true
      }],
      Table: {
        tableModel: [{
          label: '日期',
          prop: 'Date',
          display: 'true'
        }],
        tableData: [

        ]
      }
    }
  },
  methods: {

  }
}
</script>

<style>
</style>
