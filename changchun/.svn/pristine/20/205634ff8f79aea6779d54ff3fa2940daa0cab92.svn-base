<template>
  <div style="height: calc(100vh - 84px);width: 100%;">
    <YxBasicData v-model="Val" basic-data-name="物料" :field-list="FieldList" @requestMethod="RequestMethod" />
  </div>
</template>

<script>
export default {
  data() {
    return {
      Val: {},
      FieldList: [{
        label: 'FID',
        display: false,
        type: 'number',
        value: 'FID',
        edit: true
      }, {
        label: '日期',
        display: true,
        type: 'date',
        value: 'FDate',
        edit: true
      }, {
        label: '创建人',
        display: true,
        value: 'FCreatorId',
        edit: true
      }, {
        label: '创建日期',
        display: true,
        value: 'FCreateDate',
        type: 'date',
        edit: true
      }, {
        label: '修改人',
        display: true,
        value: 'FModifierId',
        type: 'input',
        edit: true
      }, {
        label: '修改日期',
        display: true,
        value: 'FModifyDate',
        type: 'date',
        edit: true
      }, {
        label: '编码',
        display: true,
        value: 'FCode',
        type: 'input',
        edit: true
      }, {
        label: '名称',
        display: true,
        value: 'FName',
        type: 'input',
        edit: true
      }],
      DataList: [{
        FID: 0,
        FDate: '',
        FCreatorId: '',
        FCreateDate: '',
        FModifierId: '',
        FModifyDate: '',
        FCode: '',
        FName: ''
      }]
    }
  },
  methods: {
    handleNewRow(callback) {
      callback({
        FID: 0,
        FDate: '',
        FCreatorId: '',
        FCreateDate: '',
        FModifierId: '',
        FModifyDate: '',
        FCode: '',
        FName: ''
      })
    },
    RequestMethod(func) {
      func()
    }
  }
}
</script>

<style>
</style>
