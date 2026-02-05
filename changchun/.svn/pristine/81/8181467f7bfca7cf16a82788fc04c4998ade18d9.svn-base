<template>
	<el-container>
		<el-main>
			<div style="height:100%;display:flex;flex-direction:column;">
				<div>
					<el-form>
						<el-form-item label="条件">

						</el-form-item>
					</el-form>
				</div>
				<div>
					<el-button icon="el-icon-plus" type="primary" @click="methods_Entry_Add">添加</el-button>
				</div>
				<div style="flex:1;height:1%;">
					<el-table :data="pagemodel" height="100%" style="width: 100%;">
						<el-table-column type="index" label="序号"></el-table-column>
						<el-table-column width="180px" prop="FBillNo" label="单据编号"></el-table-column>
						<el-table-column width="180px" prop="FDate" label="日期"></el-table-column>
						<el-table-column width="180px" prop="FCreatorId" label="创建人"></el-table-column>
						<el-table-column width="180px" prop="FCreateDate" label="创建日期"></el-table-column>
						<el-table-column width="180px" prop="FModifierId" label="修改人"></el-table-column>
						<el-table-column width="180px" prop="FModifyDate" label="修改日期"></el-table-column>
						<el-table-column width="180px" prop="FCarPlate" label="车牌号"></el-table-column>
						<el-table-column width="180px" prop="FCarUser" label="司机"></el-table-column>
						<el-table-column width="180px" prop="FEscort" label="押运员"></el-table-column>
					</el-table>
				</div>
			</div>
			<el-dialog :visible.sync="dialogVisible" width="60%">
				<yx-c-c-sjdj-edit :FID="0" :pagedata="pagedata" @SaveClick="SaveClick"></yx-c-c-sjdj-edit>
			</el-dialog>
		</el-main>
	</el-container>
</template>

<script>
	import YxCCSjdjEdit from '../Collection_registration/edit.vue'
	export default {
		name: 'Collection_registration',
		components: {
			YxCCSjdjEdit
		},
		data() {
			return {
				pagemodel: [{
					FID: 1,
					FBillNo: '1',
					FDate: '1',
					FCreatorId: '1',
					FCreateDate: '1',
					FModifierId: '1',
					FModifyDate: '1',
					FCarPlate: '1',
					FCarUser: '1',
					FEscort: '1',
					FEntry: []
				}],
				dialogVisible: false,
				pagedata:{}
			}
		},
		methods: {
			SaveClick(data) {
				this.dialogVisible = false
				console.log(data)
				this.pagemodel.push(data)
				console.log(JSON.stringify(this.pagemodel))
			},
			methods_Entry_Add()
			{
				this.dialogVisible=true
				let pagedata= {
					FID: '',
					FBillNo: '',
					FDate: '',
					FCreatorId: '',
					FCreateDate: '',
					FModifierId: '',
					FModifyDate: '',
					FCarPlate: '',
					FCarUser: '',
					FEscort: '',
					FEntry: [{
						FMedicalOrgID: '',
						Fgrxkg: '',
						Fsxxkg: '',
						Fblxkg: '',
						Fywxkg: '',
						Fhxxkg: '',
						Fdjkzl: '',
						Fbdzl: '',
						Fsjjs: '',
						Fcc: '',
					}]
				}
				this.pagedata=pagedata
			}
		}
	}
</script>

<style>
</style>
