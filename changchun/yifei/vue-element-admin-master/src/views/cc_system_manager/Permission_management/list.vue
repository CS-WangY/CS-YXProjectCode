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
      <el-dialog :close-on-click-modal="false" width="70%" :visible.sync="dialogVisible">
        <yx-modify
          :key="modifyKey"
          :field-list="BillInfo.Header"
          :row-grid="3"
          :data-packet="DataPacket"
          @SaveClick="SaveClick"
        />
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
      DataPacket: {},
      BillInfo: {
        Header: [{
          label: 'FID',
          display: false,
          type: 'number',
          value: 'FID',
          edit: true
        }, {
          label: '编码',
          display: true,
          value: 'FCode',
          edit: true
        }, {
          label: '名称',
          display: true,
          value: 'FName',
          edit: true
        }]
      },
      DataList: [{
        FID: 0,
        FCode: 'VIEW',
        FName: '查看'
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
      this.DataPacket = {}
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
