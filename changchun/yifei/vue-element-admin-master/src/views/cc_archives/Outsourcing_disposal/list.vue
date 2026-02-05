<template>
	<el-container>
		<el-main>
			<div  style="height:100%;display:flex;flex-direction:column;">
				<div>
					<el-form>
						<el-form-item label="条件">
					
						</el-form-item>
					</el-form>
				</div>
				
				<div>
					<el-button icon="el-icon-plus" type="primary" @click="dialogVisible=true">添加</el-button>
				</div>
				<div style="flex:1;height:1%;">
					<el-table :data="pagemodel" height="100%" style="width: 100%;">
						<el-table-column width="170px" prop="FBillNo" label="单据编号"></el-table-column>
						<el-table-column width="170px" prop="FDate" label="日期"></el-table-column>
						<el-table-column width="170px" prop="FCreatorId" label="创建人"></el-table-column>
						<el-table-column width="170px" prop="FCreateDate" label="创建日期"></el-table-column>
						<el-table-column width="170px" prop="FModifierId" label="修改人"></el-table-column>
						<el-table-column width="170px" prop="FModifyDate" label="修改日期"></el-table-column>
						<el-table-column width="170px" prop="FCarPlate" label="车牌号"></el-table-column>
						<el-table-column width="170px" prop="FCarUser" label="司机"></el-table-column>
						<el-table-column width="170px" prop="FEscort" label="押运员"></el-table-column>
						<el-table-column width="170px" prop="FType" label="单据类型"></el-table-column>
					</el-table>
				</div>
				
				<el-dialog :visible.sync="dialogVisible" width="60%">
					<yx-c-c-wwcz-edit :FID="0"></yx-c-c-wwcz-edit>
				</el-dialog>
			</div>
		</el-main>
	</el-container>
</template>

<script>
	import YxCCWwczEdit from '../Outsourcing_disposal/edit.vue'
	export default {
		name: 'Outsourcing_disposal',
		components: {
			YxCCWwczEdit
		},
		data() {
			return {
				pagemodel: [{
					FBillNo: "111",
					FDate: "11",
					FCreatorId: "11",
					FCreateDate: "11",
					FModifierId: "11",
					FModifyDate: "11",
					FCarPlate: "11",
					FCarUser: "11",
					FEscort: "11",
					FType: "11"
				}],
				dialogVisible: false
			}
		}
	}
</script>

<style>
</style>
