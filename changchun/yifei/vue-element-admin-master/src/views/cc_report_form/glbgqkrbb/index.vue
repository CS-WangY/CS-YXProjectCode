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
				title: '隔离宾馆情况日报表',
				conditionData: [{
					label: '日期',
					value: '',
					type: 'date',
					labelshow: true
				}],
				Table: {
					tableModel: [{
						label: '序号',
						prop: 'Seq',
						display: 'true'
					}, {
						label: '县（市、区）',
						prop: 'County',
						display: 'true'
					}, {
						label: '隔离场所名称',
						prop: 'Name',
						display: 'true'
					}, {
						label: '隔离场所地址',
						prop: 'Address',
						display: 'true'
					}, {
						label: '污水排放去向（污水处理厂名称）',
						prop: 'DischargeDirection',
						display: 'true'
					}, {
						label: '涉疫生活垃圾产生量',
						prop: 'Production',
						display: 'true'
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
