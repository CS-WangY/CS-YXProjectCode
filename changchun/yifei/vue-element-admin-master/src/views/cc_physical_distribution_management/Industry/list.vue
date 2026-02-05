<template>
	<el-container>
		<el-main>
			<div style="margin: 5px;">
				<el-form>
					<el-form-item label="条件">

					</el-form-item>
				</el-form>
				<el-button icon="el-icon-plus" type="primary" @click="dialogVisible=true">新增</el-button>
				<el-table :data="pagemodel">
					<el-table-column type="expand">
						<template slot-scope="scope">
							<el-table :data="scope.row.FEntry" size="mini">
								<el-table-column label="序号" prop="FSEQ"></el-table-column>
								<el-table-column label="处置单位" prop="FDisposalName"></el-table-column>
								<el-table-column label="车牌号" prop="FCarPlate"></el-table-column>
								<el-table-column label="感染性" prop="Fgrxkg"></el-table-column>
								<el-table-column label="损伤性" prop="Fsxxkg"></el-table-column>
								<el-table-column label="病理性" prop="Fblxkg"></el-table-column>
								<el-table-column label="药物性" prop="Fywxkg"></el-table-column>
								<el-table-column label="化学性" prop="Fhxxkg"></el-table-column>
								<el-table-column label="移出单位" prop="FMoveName"></el-table-column>
								<el-table-column label="移出单位区域" prop="FMoveAddress"></el-table-column>
							</el-table>
						</template>
					</el-table-column>
					<el-table-column label="单据编号" prop="FBillNo"></el-table-column>
					<el-table-column label="日期" prop="FDate"></el-table-column>
					<el-table-column label="创建人" prop="FCreatorId"></el-table-column>
					<el-table-column label="创建日期" prop="FCreateDate"></el-table-column>
					<el-table-column label="修改人" prop="FModifierId"></el-table-column>
					<el-table-column label="修改日期" prop="FModifyDate"></el-table-column>
					<el-table-column label="车牌号" prop="FCarPlate"></el-table-column>
					<el-table-column label="司机" prop="FCarUser"></el-table-column>
					<el-table-column label="押运员" prop="FEscort"></el-table-column>
				</el-table>
				<el-dialog :visible.sync="dialogVisible" width="60%">
					<yx-c-c-thy-edit :FID="0"></yx-c-c-thy-edit>
				</el-dialog>
			</div>
		</el-main>
	</el-container>
</template>

<script>
	import YxCCThyEdit from '../Industry/edit.vue'
	export default {
		name: 'Industry',
		components: {
			YxCCThyEdit
		},
		data() {
			return {
				dialogVisible: false,
				pagemodel: [{
					FID: "",
					FBillNo: "第一条",
					FDate: "",
					FCreatorId: "",
					FCreateDate: "",
					FModifierId: "",
					FModifyDate: "",
					FCarPlate: "",
					FCarUser: "",
					FEscort: "",
					FEntry: [{
						FEntryID: '123',
						FID: '123',
						FSEQ: '123',
						FDisposalName: '123',
						FCarPlate: '123',
						Fgrxkg: '123',
						Fsxxkg: '123',
						Fblxkg: '123',
						Fywxkg: '123',
						Fhxxkg: '123',
						FMoveName: '123',
						FMoveAddress: '123',

					}]
				}]
			}
		},
		methods: {

		}
	}
</script>

<style>
</style>
