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
      title: '机构医废转移情况统计表',
      conditionData: [{
        label: '日期',
        value: '',
        type: 'date',
        labelshow: true
      }],
      Table: {
        tableModel: [{
          label: '序号',
          prop: 'Seq',
          display: 'true'
        }, {
          label: '名称',
          prop: 'Name',
          display: 'true'
        }, {
          label: '县（市）区',
          prop: 'County',
          display: 'true'
        }, {
          label: '地址',
          prop: 'Address',
          display: 'true'
        }, {
          label: '类型',
          prop: 'Type',
          display: 'true'
        }, {
          label: '容纳人数',
          prop: 'Capacity',
          display: 'true'
        }, {
          label: '入住人数',
          prop: 'Occupancy',
          display: 'true'
        }, {
          label: '现场负责人',
          prop: 'Principals',
          display: 'true'
        }, {
          label: '负责人电话',
          prop: 'PrincipalsTel',
          display: 'true'
        }, {
          label: '医废处置单位',
          prop: 'DisposalUnit',
          display: 'true'
        }, {
          label: '是否启用',
          prop: 'Enable',
          display: 'true'
        }, {
          label: '日医废转移量',
          prop: 'Transfer',
          display: 'true'
        }, {
          label: '备注',
          prop: 'Note',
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
