<template>
  <div style="height: calc(100vh - 84px);width: 100%;display: flex;flex-direction: column;overflow: auto;">
    <yx-data-list ref="refDataTable" :bill-info="BillInfo" :data-list="DataList" :total="DataList.length">
      <template v-slot:FilterFront>
        <el-row>
          <el-col :span="24" style="background-color: #fafcff;">
            <el-button class="noBorder" @click="methods_addbtn_click">新增</el-button>
            <el-button class="noBorder" @click="methods_updatebtn_click">修改</el-button>
            <el-button class="noBorder" @click="methods_delbtn_click">删除</el-button>
          </el-col>
        </el-row>
      </template>
    </yx-data-list>
    <div>
      <el-dialog :close-on-click-modal="false" destroy-on-close width="70%" :visible.sync="dialogVisible">
        <yx-modify
          :key="modifyKey"
          :field-list="BillInfo.Header"
          :row-grid="3"
          :data-packet="DataPacket"
          @SaveClick="SaveClick"
        >
          <template v-slot:DescriptionsAfter>
            <YxEditTable
              v-model="DataPacket.Entry"
              row-index-prop="FSEQ"
              :field-list="BillInfo.Entity"
              @handleNewRow="handleEntryNewRow"
            />
          </template>
        </yx-modify>
      </el-dialog>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      modifyKey: '',
      dialogVisible: false,
      OperationType: '',
      DataPacket: {
        FType: 2,
        FEntry: [{}]
      },
      BillInfo: {
        Header: [{
          label: 'FID',
          display: false,
          type: 'number',
          value: 'FID',
          edit: true
        }, {
          label: '单据编号',
          display: true,
          value: 'FBillNo',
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
          type: 'date',
          value: 'FCreateDate',
          edit: true
        }, {
          label: '修改人',
          display: true,
          value: 'FModifierId',
          edit: true
        }, {
          label: '修改日期',
          display: true,
          type: 'date',
          value: 'FModifyDate',
          edit: true
        }, {
          label: '出入类型',
          display: true,
          value: 'FType',
          type: 'select',
          edit: false,
          option: [{
            value: 1,
            label: '入库'
          }, {
            value: 2,
            label: '出库'
          }]
        }],
        Entity: [{
          label: '主键',
          display: false,
          type: 'number',
          value: 'FEntryID',
          edit: true
        }, {
          label: '外键',
          display: false,
          type: 'number',
          value: 'FID',
          edit: true
        }, {
          label: '序号',
          display: false,
          type: 'number',
          value: 'FSEQ',
          edit: true,
          width: '150'
        }, {
          label: '类别',
          display: true,
          value: 'FType',
          edit: true
        }, {
          label: '废物代码',
          display: true,
          value: 'FWLDM',
          edit: true
        }, {
          label: '重量（kg）',
          display: true,
          type: 'number',
          precision: 8,
          value: 'FZL',
          edit: true
        }]
      },
      DataList: [{
        'FType': 2,
        'FBillNo': 'CK20221014001',
        'FDate': '2022-10-14',
        'FCreateDate': '2022-10-14',
        'FModifyDate': '2022-10-14',
        'Entry': [],
        'FModifierId': '张三',
        'FCreatorId': '张三'
      }]
    }
  },
  created() {
    this.methods_refresh_modifyKey()
  },
  methods: {
    methods_refresh_modifyKey() {
      this.modifyKey = (new Date()).valueOf().toString()
    },
    methods_addbtn_click() {
      this.OperationType = 'New'
      this.DataPacket = {
        FType: 2
      }
      this.methods_refresh_modifyKey()
      this.dialogVisible = true
    },
    SaveClick(data) {
      if (this.OperationType === 'New') {
        this.DataList.push(data)
      } else {

      }
      this.dialogVisible = false
    },
    handleEntryNewRow(callback, maxIndex) {
      callback({
        FEntryID: 0,
        FID: 0,
        FSEQ: maxIndex + 1,
        FType: 0,
        FWLDM: 0,
        FZL: 0
      })
    },
    methods_get_selected_rows() {
      return this.$refs.refDataTable.GetSelectedRows()
    },
    methods_delbtn_click() {
      const selRow = this.methods_get_selected_rows()
      this.DataList = this.DataList.filter(function(val) {
        return selRow.indexOf(val) === -1
      })
    },
    methods_updatebtn_click() {
      this.OperationType = 'Edit'
      const selRow = this.methods_get_selected_rows()
      if (selRow.length === 1) {
        this.DataPacket = selRow[0]
        this.methods_refresh_modifyKey()
        this.dialogVisible = true
      }
    }
  }
}
</script>

<style>

</style>
