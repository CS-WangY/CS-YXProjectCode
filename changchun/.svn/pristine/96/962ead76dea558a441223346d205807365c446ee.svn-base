<template>
  <div>
    <el-descriptions :column="RowGrid" :border="true">
      <template v-for="item in SetupData.modelData">
        <el-descriptions-item :span="item.grid">
          <template slot="label">
            {{ item.title }}
          </template>
          <!-- <component :is="ElInput"></component> -->
          <el-input
            v-if="item.type=='input'"
            v-model="item.bindmodel"
            style="width:100%"
            :disabled="item.isdisable"
            :placeholder="'请输入'+item.title"
          />
          <el-date-picker
            v-else-if="item.type=='date'"
            v-model="item.bindmodel"
            :disabled="item.isdisable"
            style="width:100%"
            type="date"
            placeholder="选择日期"
          />
          <el-select
            v-else-if="item.type=='select'"
            v-model="item.bindmodel"
            :disabled="item.isdisable"
			filterable
            style="width:100%"
            :placeholder="'请选择'+item.title"
            @change="methods_change"
          >
            <template v-for="(items,index) in item.option">
              <el-option :value="items.value1" :label="items.label" />
            </template>
          </el-select>
          <el-input-number min="0" v-else-if="item.type=='number'" v-model="item.bindmodel" :disabled="item.isdisable" style="width:100%" />
        </el-descriptions-item>
      </template>
    </el-descriptions>
    <el-row>
      <el-col :span="22">
        <div style="width: 100%;height: 1px;" />
      </el-col>
      <el-col :span="2">
        <el-button type="primary" style="margin-top: 10px;" @click="methods_click">保存</el-button>
      </el-col>
    </el-row>
  </div>
</template>

<script>
export default {
  name: 'YxEdit',
  props: {
    FieldList: {
      type: Array,
      default: () => []
    },
    DataList: {
      type: Object,
      default: () => {}
    },
    RowGrid: {
      type: Number,
      default: 0
    }
  },
  data() {
    return {
      asd: '111',
      list: [
        {
          label: '111',
          value: '111'
        }, {
          label: '222',
          value: '222'
        }, {
          label: '333',
          value: '333'
        }
      ],
      SetupData: {
        rowgrid: 0,
        modelData: [

        ]
      }

    }
  },
  mounted() {
	  //console.log(JSON.stringify(this.SetupData))
	    console.log(JSON.stringify(this.DataList))
	    console.log(JSON.stringify(this.FieldList))
	  
  	this.methods_DataProcessing();
  },
  beforeCreate() {
  	console.log('masterpage beforeCreate')
  },
  created() {
  	console.log('masterpage created')
  },
  beforeMount() {
  	console.log('masterpage beforeMount')
  },
  beforeDestroy() {
  	console.log('masterpage beforeDestroy')
  },
  destroyed() {
  	console.log('masterpage destroyed')
  },
  methods: {
    methods_change(index) {
      console.log(index)
    },
    methods_DataProcessing() {
      const _this = this

      for (let i = 0; i <= this.FieldList.length - 1; i++) {
        const modelData = {
          name: 'input2',
          title: '111', // 文字标题
          bindmodel: '111', // 绑定值
          type: 'input', // 输入类型
          grid: 1,
          isdisable: false,
          option: [
          ]
        }
        modelData.name = this.FieldList[i].value
        modelData.title = this.FieldList[i].label
        modelData.bindmodel = this.DataList[this.FieldList[i].value]
		if(this.FieldList[i].type||this.FieldList[i].type=='undefined')
		{
			modelData.type = this.FieldList[i].type
		}
        if (this.FieldList[i].isdisable) {
          modelData.isdisable = this.FieldList[i].isdisable
        }
        if (this.FieldList[i].option) {
          for (let k = 0; k <= this.FieldList[i].option.length - 1; k++) {
            const options = {
              label: '',
              value1: ''
            }
            options.value1 = this.FieldList[i].option[k].value
            options.label = this.FieldList[i].option[k].label
            modelData.option.push(options)
          }
          // modelData.option=this.FieldList[i].option
        }
        this.SetupData.modelData.push(modelData)
      }
      //console.log(JSON.stringify(this.SetupData))
      //console.log(JSON.stringify(this.DataList))
      //console.log(JSON.stringify(this.FieldList))
    },
    methods_click() {
      const retdata = new Object()
      for (let i = 0; i <= this.SetupData.modelData.length - 1; i++) {
        retdata[this.SetupData.modelData[i].name] = this.SetupData.modelData[i].bindmodel
        // retdata+="'"+this.modelData[i].name+"':'"+this.modelData[i].bindmodel+"',"
      }
      // retdata=retdata.substr(0,retdata.length-1)
      // retdata+="}"
      console.log(retdata)

      this.$emit('SaveClick', this.DataPacket)
    }
  }

}
</script>

<style>
</style>
