<template>
  <div style="height: 100%;display: flex;flex-direction: column;overflow: auto;">
    <el-descriptions v-if="status" :column="RowGrid" :border="true">
      <template v-for="(item, key) in FieldList">
        <el-descriptions-item v-if="item.display" :key="key" :span="item.grid">
          <template slot="label">
            {{ item.label }}
          </template>
          <yx-field
            :key="item.value+'_'+key"
            v-model="DataPacket[item.value]"
            :upper-strata-data="DataPacket"
            :field-info="item"
            @methods_basedata_change="methods_basedata_change"
          />
        </el-descriptions-item>
      </template>
    </el-descriptions>
    <slot name="DescriptionsAfter" />
    <el-row>
      <el-col :offset="21" :span="3" style="text-align: center;">
        <el-button style="margin: 5px;width: 80px;" type="primary" @click="SaveClick">保存</el-button>
      </el-col>
    </el-row>
  </div>
</template>

<script>
export default {
  name: 'YxModify',
  props: {
    RowGrid: {
      type: Number,
      default: 0
    },
    FieldList: {
      type: Array,
      default: () => []
    },
    DataPacket: {
      type: Object,
      default: () => {}
    }
  },
  data() {
    return {
      DescriptionsKey: '',
      status: true
    }
  },
  created() {
    this.methods_refresh_descriptionsKey()
  },
  methods: {
    SaveClick() {
      this.$emit('SaveClick', this.DataPacket)
      console.log(JSON.stringify(this.DataPacket))
    },
    methods_refresh_descriptionsKey() {
      this.DescriptionsKey = this.methods_get_key()
    },
    methods_get_key() {
      return (new Date()).valueOf().toString()
    },
    methods_basedata_change(fun) {
      // this.methods_refresh_descriptionsKey()
    }
  }
}
</script>

<style>
</style>
