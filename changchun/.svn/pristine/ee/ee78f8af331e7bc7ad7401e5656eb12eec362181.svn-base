<template>
  <el-container>
    <el-main>
      <div>
        <yx-report :condition-data="conditionData" :table="Table">
          <template v-slot:TableColumn>
            <div style="text-align: center;">
              <h1>{{ title }}</h1>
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
      title: '医疗废物收集处置台账',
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
