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
      title: '医疗废物收集、处置、贮存情况',
      conditionData: [{
        label: '年度',
        value: '',
        type: 'year',
        labelshow: true
      }],
      Table: {
        tableModel: [{
          label: '序号',
          prop: 'Seq',
          display: 'true',
          width: '50'
        }, {
          label: '区域',
          prop: 'region',
          display: 'true',
          width: '100'
        }, {
          label: '废物收集量',
          display: 'true',
          sub: [{
            label: '第一级',
            display: 'true',
            sub: [{
              label: '定点医院',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '黄码医院',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '方舱医院',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '方舱隔离点',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '发热门诊',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            }
            ]
          },
          {
            label: '第二级',
            display: 'true',
            sub: [{
              label: '核酸检测机构',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '110'
            },
            {
              label: '核酸采集点',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            }
            ]
          },
          {
            label: '第三级',
            display: 'true',
            sub: [{
              label: '隔离宾馆',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '隔离小区',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '隔离学校',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            }
            ]
          },
          {
            label: '第四级',
            display: 'true',
            sub: [{
              label: '其他医疗机构',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '110'
            }]
          },
          {
            label: '合计',
            prop: 'YFSJ_DDYY',
            display: 'true',
            width: '80'
          }
          ]
        }, {
          label: '处置量',
          display: 'true',
          sub: [{
            label: '第一级',
            display: 'true',
            sub: [{
              label: '定点医院',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '黄码医院',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '方舱医院',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '方舱隔离点',
              display: 'true',
              width: '100',
              sub: [{
                label: '合计',
                prop: 'YFSJ_DDYY',
                display: 'true',
                width: '100'
              }, {
                label: '自行处置量',
                prop: 'YFSJ_DDYY',
                display: 'true',
                width: '100'
              },
              {
                label: '协同处置量',
                prop: 'YFSJ_DDYY',
                display: 'true',
                width: '100'
              },
              {
                label: '协同处置单位',
                prop: 'YFSJ_DDYY',
                display: 'true',
                width: '110'
              }]
            },
            {
              label: '发热门诊',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            }
            ]
          },
          {
            label: '第二级',
            display: 'true',
            sub: [{
              label: '核酸检测机构',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '110'
            },
            {
              label: '核酸采集点',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            }
            ]
          },
          {
            label: '第三级',
            display: 'true',
            sub: [{
              label: '隔离宾馆',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '隔离小区',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '隔离学校',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            }
            ]
          },
          {
            label: '第四级',
            display: 'true',
            sub: [{
              label: '其他医疗机构',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '110'
            }]
          },
          {
            label: '合计',
            prop: 'YFSJ_DDYY',
            display: 'true',
            width: '80'
          }
          ]
        }, {
          label: '当日新增贮存量',
          display: 'true',
          sub: [{
            label: '第一级',
            display: 'true',
            sub: [{
              label: '定点医院',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '黄码医院',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '方舱医院',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '方舱隔离点',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '发热门诊',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            }
            ]
          },
          {
            label: '第二级',
            display: 'true',
            sub: [{
              label: '核酸检测机构',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '110'
            },
            {
              label: '核酸采集点',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            }
            ]
          },
          {
            label: '第三级',
            display: 'true',
            sub: [{
              label: '隔离宾馆',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '隔离小区',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            },
            {
              label: '隔离学校',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '100'
            }
            ]
          },
          {
            label: '第四级',
            display: 'true',
            sub: [{
              label: '其他医疗机构',
              prop: 'YFSJ_DDYY',
              display: 'true',
              width: '110'
            }]
          },
          {
            label: '合计',
            prop: 'YFSJ_DDYY',
            display: 'true',
            width: '80'
          }
          ]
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
