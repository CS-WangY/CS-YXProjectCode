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
      <el-dialog :close-on-click-modal="false" center destroy-on-close width="70%" :visible.sync="dialogVisible">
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
      OperationType: '',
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
          type: 'basicdata',
          field_list: [{
            label: '编码',
            display: true,
            value: 'FCode'
          }, {
            label: '名称',
            display: true,
            value: 'FName'
          }],
          basic_data_name: '人员',
          primary_key: 'FID',
          data_packet_name: 'FModifier',
          display_properties: 'FName',
          edit: true
        }, {
          label: '人员编码',
          display: true,
          value: 'FModifierId.FCode',
          type: 'basicdata_properties',
          basic_data_packet_name: 'FModifier',
          display_properties: 'FCode',
          edit: true
        }, {
          label: '修改日期',
          display: true,
          type: 'date',
          value: 'FModifyDate',
          edit: true
        }, {
          label: '累计上日库存',
          display: true,
          value: 'Fljsrkc',
          type: 'number',
          precision: 2,
          edit: true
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
          label: '日收集量',
          display: true,
          type: 'number',
          value: 'Frsjl',
          edit: true,
          width: '150'
        }, {
          label: '1号线处置量（kg）',
          display: true,
          type: 'number',
          value: 'Fczl1',
          edit: true,
          width: '150'
        }, {
          label: '2号线处置量（kg）',
          display: true,
          type: 'number',
          value: 'Fczl2',
          edit: true,
          width: '150'
        }, {
          label: '外委处置1',
          display: true,
          type: 'number',
          precision: 8,
          value: 'Fwwcz1',
          edit: true,
          width: '150'
        }, {
          label: '外委处置2',
          display: true,
          type: 'number',
          precision: 8,
          value: 'Fwwcz2',
          edit: true,
          width: '150'
        }, {
          label: '库存',
          display: true,
          type: 'number',
          precision: 8,
          value: 'FKC',
          edit: true,
          width: '150'
        }, {
          label: '炉渣',
          display: true,
          type: 'number',
          value: 'Flz',
          edit: true,
          width: '150'
        }, {
          label: '飞灰',
          display: true,
          type: 'number',
          value: 'Ffh',
          edit: true,
          width: '150'
        }, {
          label: '碱消耗',
          display: true,
          type: 'number',
          value: 'Fjxh',
          edit: true,
          width: '150'
        }, {
          label: '石灰消耗',
          display: true,
          type: 'number',
          value: 'Fshxh',
          edit: true,
          width: '150'
        }, {
          label: '活性炭',
          display: true,
          type: 'number',
          value: 'Fhxt',
          edit: true,
          width: '150'
        }, {
          label: '水',
          display: true,
          type: 'number',
          value: 'Fwater',
          edit: true,
          width: '150'
        }, {
          label: '电',
          display: true,
          type: 'number',
          value: 'Felectric',
          edit: true,
          width: '150'
        }, {
          label: '污水',
          display: true,
          type: 'number',
          value: 'Fsewage',
          edit: true,
          width: '150'
        }, {
          label: '磷酸三钠',
          display: true,
          type: 'number',
          value: 'Flssn',
          edit: true,
          width: '150'
        }, {
          label: '工业盐',
          display: true,
          type: 'number',
          value: 'Fgyy',
          edit: true,
          width: '150'
        }, {
          label: '吨袋',
          display: true,
          type: 'number',
          value: 'Fdd',
          edit: true,
          width: '150'
        }]
      },
      DataList: [{
        'FBillNo': 'SCRSJ20221014',
        'FDate': '2022-10-14',
        'FCreatorId': '张三',
        'FCreateDate': '2022-10-14',
        'FModifierId': 1000,
        'FModifier': {
          'FName': '测试',
          'FCode': 'Test'
        },
        'FModifyDate': '2022-10-14',
        'Fljsrkc': 20,
        Entry: [{
          FEntryID: '11',
          FID: '11',
          FSEQ: '11',
          Frsjl: '11',
          Fczl1: '11',
          Fczl2: '11',
          Fwwcz1: '11',
          Fwwcz2: '11',
          FKC: '11',
          Flz: '11',
          Ffh: '11',
          Fjxh: '11',
          Fshxh: '11',
          Fhxt: '11',
          Fwater: '11',
          Felectric: '11',
          Fsewage: '11',
          Flssn: '11',
          Fgyy: '11',
          Fdd: '11'
        }]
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
    handleEntryNewRow(callback, maxIndex) {
      callback({
        FEntryID: 0,
        FID: 0,
        FSEQ: maxIndex + 1,
        Frsjl: 0,
        Fczl1: 0,
        Fczl2: 0,
        Fwwcz1: 0,
        Fwwcz2: 0,
        FKC: 0,
        Flz: 0,
        Ffh: 0,
        Fjxh: 0,
        Fshxh: 0,
        Fhxt: 0,
        Fwater: 0,
        Felectric: 0,
        Fsewage: 0,
        Flssn: 0,
        Fgyy: 0,
        Fdd: 0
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
        this.DataPacket = { ...selRow[0] }
        this.methods_refresh_modifyKey()
        this.dialogVisible = true
      }
    }
  }
}
</script>
<style lang="scss" scoped>

</style>
