<template>
  <el-input :value="computed_text" disabled />
</template>

<script>
export default {
  name: 'YxBasicDataProperties',
  props: {
    BasicDataPacketName: {
      type: String,
      default: ''
    },
    DisplayProperties: {
      type: String,
      default: ''
    },
    UpperStrataData: {
      type: Object,
      default: () => {}
    }
  },
  data() {
    return {

    }
  },
  computed: {
    computed_text() {
      if (this.UpperStrataData) {
        const val = this.UpperStrataData[this.BasicDataPacketName]
        if (val) {
          return val[this.DisplayProperties]
        }
      }
      return ''
    }
  }
}
</script>

<style>
</style>
