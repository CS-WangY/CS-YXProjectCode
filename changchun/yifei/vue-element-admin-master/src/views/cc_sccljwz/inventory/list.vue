<template>
  <div style="height: calc(100vh - 84px);width: 100%;display: flex;flex-direction: column;overflow: auto;">
    <yx-data-list :bill-info="BillInfo" :data-list="DataList" :total="DataList.length" />
  </div>
</template>

<script>
export default {
  data() {
    return {
      dialogVisible: false,
      DataPacket: {},
      BillInfo: {
        Header: [{
          label: 'FID',
          display: false,
          type: 'number',
          value: 'FID',
          edit: true
        }, {
          label: '物料编码',
          display: true,
          value: 'FCode',
          edit: true
        }, {
          label: '物料名称',
          display: true,
          value: 'FName',
          edit: true
        }, {
          label: '仓库',
          display: true,
          value: 'FStock',
          edit: true
        }, {
          label: '单位',
          display: true,
          value: 'FUnit',
          edit: true
        }, {
          label: '库存数',
          display: true,
          value: 'FQty',
          edit: true
        }]
      },
      DataList: [{
        FID: 0,
        FCode: '001',
        FName: '测试',
        FStock: '测试',
        FUnit: 'kg',
        FQty: '20'
      }]
    }
  },
  methods: {
    methods_addbtn_click() {
      this.DataPacket = {}
      this.dialogVisible = true
    },
    SaveClick(data) {
      this.DataList.push(data)
      this.dialogVisible = false
    }
  }
}
</script>

<style>
</style>
