<template>
	<div>
		<div style="margin: 5px;">
			<el-form :inline="true">
				<template v-for="item in ConditionData">
					<el-form-item :label="item.labelshow?item.label:''">
						<el-input v-if="item.type=='input'" :style="'width:'+item.width+'px;'" v-model="item.value"
							:placeholder="'请输入'+item.label" />
						<el-date-picker v-else-if="item.type=='date'" :style="'width:'+item.width+'px;'"
							v-model="item.value" :placeholder="'请选择'+item.label" />
						<el-date-picker v-else-if="item.type=='year'" :style="'width:'+item.width+'px;'"
							v-model="item.value" type="year" value-format="yyyy" :placeholder="'请选择'+item.label" />
						<el-date-picker v-else-if="item.type=='month'" :style="'width:'+item.width+'px;'"
							v-model="item.value" type="month" value-format="yyyy-MM" :placeholder="'请选择'+item.label" />
						<el-select v-else-if="item.type=='select'" :style="'width:'+item.width+'px;'"
							v-model="item.value" filterable :placeholder="'请选择'+item.label">
							<template v-for="items in item.option">
								<el-option :label="items.label" :value="items.value" />
							</template>
						</el-select>
						<el-input-number v-else-if="item.type=='number'" v-model="item.value" />
					</el-form-item>
				</template>
				<el-form-item>
					<el-button icon="el-icon-search" type="primary" @click="methods_search_click">搜索</el-button>
				</el-form-item>
				<el-form-item>
					<el-button icon="el-icon-download" @click="methods_download_click">导出</el-button>
				</el-form-item>
			</el-form>
			<slot name="TableColumn" />
			<div style="text-align: center;width: 100%;align-items: center;">
				<el-table :data="Table.tableData" show-summary style="width: 100%;">
					<template v-for="item in Table.tableModel">
						<el-table-column v-if="item.display" :label="item.label" :prop="item.prop"
							:width="item.width?item.width:''">
							<template v-if="item.sub&&item.sub.length>0" v-for="items in item.sub">
								<el-table-column :label="items.label" :prop="items.prop" v-if="items.display"
									:width="items.width?items.width:''">
									<template v-if="items.sub&&items.sub.length>0" v-for="itemd in items.sub">
										<el-table-column :label="itemd.label" :prop="itemd.prop" v-if="itemd.display"
											:width="itemd.width?itemd.width:''">
												<template v-if="itemd.sub&&itemd.sub.length>0" v-for="itemd1 in itemd.sub">
													<el-table-column :label="itemd1.label" :prop="itemd1.prop" v-if="itemd1.display"
														:width="itemd1.width?itemd1.width:''">
												
													</el-table-column>
												</template>
										</el-table-column>
									</template>
								</el-table-column>
							</template>
						</el-table-column>
					</template>
				</el-table>
			</div>

		</div>

	</div>
</template>

<script>
	export default {
		name: 'YxReport',
		props: {
			ConditionData: {
				type: Array,
				default: () => []
			},
			Table: {
				type: Object,
				default: () => {}
			}
		},
		data() {
			return {
				// conditionData:[
				// 	{
				//		labelshow:true,
				// 		label:"",
				// 		value:"",
				// 		type:"",
				// 		option:[]
				// 	}
				// ],
				// table:{
				// 	tableModel:[
				// 		{
				// 			label:"",
				// 			prop:"",
				// 			display:"",
				// 		}
				// 	],
				// 	tableData:[

				// 	]
				// }
			}
		},
		methods: {
			methods_search_click() {
				this.$emit('SearchClick', "Search")
			},
			methods_download_click() {
				this.$emit('DownloadClick', "Download")
			}
		}
	}
</script>

<style>
</style>
