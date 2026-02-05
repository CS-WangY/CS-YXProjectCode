<template>
  <div>
    <template v-if="FieldInfo.type=='input'||FieldInfo.type===undefined">
      <el-input
        v-model="innerValue"
        :disabled="computed_edit"
        style="width:100%"
        :placeholder="'请输入'+(FieldInfo.label ? FieldInfo.label:'')"
      />
    </template>
    <template v-else-if="FieldInfo.type=='basicdata'">
      <YxBasicData
        v-model="innerValue"
        :disabled="computed_edit"
        :drawer-size="FieldInfo.drawer_size"
        :basic-data-name="FieldInfo.basic_data_name"
        :field-list="FieldInfo.field_list"
        :primary-key="FieldInfo.primary_key"
        :data-packet-name="FieldInfo.data_packet_name"
        :upper-strata-data="UpperStrataData"
        :display-properties="FieldInfo.display_properties"
        @input="methods_basedata_change"
      />
    </template>
    <template v-if="FieldInfo.type=='basicdata_properties'">
      <YxBasicDataProperties
        :upper-strata-data="UpperStrataData"
        :display-properties="FieldInfo.display_properties"
        :basic-data-packet-name="FieldInfo.basic_data_packet_name"
      />
    </template>
    <template v-else-if="FieldInfo.type=='number'">
      <el-input-number
        v-model.number="innerValue"
        style="width:100%"
        :precision="FieldInfo.precision"
        :max="FieldInfo.max"
        :min="FieldInfo.min"
        :controls="FieldInfo.controls"
        controls-position="right"
        :disabled="computed_edit"
      />
    </template>
    <template v-else-if="FieldInfo.type=='date'||FieldInfo.type=='datetime'">
      <el-date-picker
        v-model="innerValue"
        style="width:100%"
        :type="FieldInfo.type"
        :format="FieldInfo.format?FieldInfo.format:(FieldInfo.type=='date'? 'yyyy-MM-dd':'yyyy-MM-dd HH:mm:ss')"
        :value-format="FieldInfo.valueformat?FieldInfo.valueformat:(FieldInfo.type=='date'? 'yyyy-MM-dd':'yyyy-MM-dd HH:mm:ss')"
        placeholder="选择日期"
        :disabled="computed_edit"
      />
    </template>
    <template v-else-if="FieldInfo.type=='select'">
      <el-select v-model="innerValue" :disabled="computed_edit" style="width:100%" :placeholder="'请选择'+(FieldInfo.label ? FieldInfo.label:'')">
        <template v-for="(item1,key1) in FieldInfo.option">
          <el-option :key="key1" :value="item1.value" :label="item1.label" />
        </template>
      </el-select>
    </template>
  </div>
</template>

<script>
export default {
  name: 'YxField',
  props: {
    FieldInfo: {
      type: Object,
      default: () => {}
    },
    value: {
      type: [Number, String, Object, Date]
    },
    UpperStrataData: {
      type: Object,
      default: () => {}
    },
    editability: {
      type: Number,
      default: 2
    }
  },
  data() {
    return {
      innerValue: this.value
    }
  },
  computed: {
    computed_edit() {
      if (this.editability === 0) {
        // 不允许编辑
        return true
      }
      if (this.editability === 1) {
        // 允许编辑
        return false
      } else {
        // 由字段信息edit决定
        return !this.FieldInfo.edit
      }
    }
  },
  watch: {
    'innerValue'(newVal, oldVal) {
      this.$emit('input', newVal)
    }
  },
  methods: {
    methods_basedata_change(e) {
      if (this.UpperStrataData) {
        this.$set(this.UpperStrataData, this.FieldInfo.value, e)
      }
    }
  }
}
</script>

<style>
</style>
