<template>
	<div style="height:100%;display:flex;flex-direction:column;">
		<div>
			<el-form>
				<el-form-item label="条件"></el-form-item><!-- 过滤组件-->
			</el-form>
		</div>
		<div>
			<el-button icon="el-icon-plus" type="primary" @click="methods_Entry_add">新增</el-button>
		</div>
		<div  style="flex:1;height:1%;">
			<el-table :data="pagedata" height="100%" style="width: 100%;flex: 1;height: 1%;">
				<el-table-column prop="FCode" label="编码">
				</el-table-column>
				<el-table-column prop="FName" label="名称">
				</el-table-column>
				<el-table-column prop="FDate" label="日期">
				</el-table-column>
				<el-table-column prop="FCreatorId" label="创建人">
				</el-table-column>
				<el-table-column prop="FCreatorId" label="创建日期">
				</el-table-column>
				<el-table-column prop="FModifierId" label="修改人">
				</el-table-column>
				<el-table-column prop="FModifyDate" label="修改日期">
				</el-table-column>
				<el-table-column prop="FAddress" label="地址">
				</el-table-column>
				<el-table-column prop="FMedicalType" label="类别">
				</el-table-column>
				<el-table-column prop="FContact" label="机构联系人">
				</el-table-column>
				<el-table-column prop="FPhone" label="机构联系电话">
				</el-table-column>
				<el-table-column prop="FYearOutputT" label="年产量(吨)">
				</el-table-column>
				<el-table-column prop="FYearOutputK" label="年产量(千克)">
				</el-table-column>
				<el-table-column prop="FDisposalVolT" label="实际处置量(吨)">
				</el-table-column>
				<el-table-column prop="FDisposalVolK" label="实际处置量(千克)">
				</el-table-column>
				<el-table-column prop="FJoinType" label="联单方式">
				</el-table-column>
				<el-table-column prop="FProtocolUser" label="处置协议签订人">
				</el-table-column>
				<el-table-column prop="FProtocolDate" label="协议签订日期">
				</el-table-column>
				<el-table-column prop="FProtocolSDate" label="协议开始日期">
				</el-table-column>
				<el-table-column prop="FProtocolEDate" label="协议终止日期">
				</el-table-column>
				<el-table-column prop="FCarPlate" label="车辆号牌">
				</el-table-column>
				<el-table-column prop="FCarUser" label="司机">
				</el-table-column>
				<el-table-column prop="FEscort" label="押运员">
				</el-table-column>
				<el-table-column prop="FTransportType" label="清运方式">
				</el-table-column>
				<el-table-column prop="FTransportRate" label="清运频次">
				</el-table-column>
				<el-table-column prop="FDisposalOrg" label="处置单位">
				</el-table-column>
				<el-table-column prop="FType" label="机构处置类型">
				</el-table-column>
			</el-table>

		</div>
		<el-dialog v-if="dialogVisible" :destroy-on-close="true" :visible.sync="dialogVisible" width="60%">
			<yx-cc-edit :FID="0" :pagedata="pagedatas" @SaveClick="methods_SaveClick"></yx-cc-edit>
		</el-dialog>
	</div>
</template>

<script>
	import YxCcEdit from '../medical_institution/edit.vue'
	import {GetMedicalOrgList} from '@/api/MedicalOrg'
	export default {
		name: 'medical_institution',
		components: {
			YxCcEdit
		},
		data() {
			return {
				dialogVisible: false,
				pagedata: [{
					FID: "",
					FCode: "",
					FName: "",
					FDate: "",
					FCreatorId: "",
					FCreateDate: "",
					FModifierId: "",
					FModifyDate: "",
					FAddress: "",
					FMedicalType: "",
					FContact: "",
					FPhone: "",
					FYearOutputT: "",
					FYearOutputK: "",
					FDisposalVolT: "",
					FDisposalVolK: "",
					FJoinType: "",
					FProtocolUser: "",
					FProtocolDate: "",
					FProtocolSDate: "",
					FProtocolEDate: "",
					FCarPlate: "",
					FCarUser: "",
					FEscort: "",
					FTransportType: "",
					FTransportRate: "",
					FDisposalOrg: "",
					FType: ""
				}],
				pagedatas: {}
			}
		},
		created(){
			// this.methods_GetDate_MedicalOrg()
		},
		methods: {
			methods_GetDate_MedicalOrg(){
				GetMedicalOrgList().then((data)=>{
					console.log(data)
				})
			},
			methods_SaveClick(data) {
				console.log(JSON.stringify(data))
				this.dialogVisible = false
			},
			methods_Entry_add() {

				let data = {
					FID: "",
					FCode: "",
					FName: "",
					FDate: "",
					FCreatorId: "",
					FCreateDate: "",
					FModifierId: "",
					FModifyDate: "",
					FAddress: "",
					FMedicalType: "",
					FContact: "",
					FPhone: "",
					FYearOutputT: "",
					FYearOutputK: "",
					FDisposalVolT: "",
					FDisposalVolK: "",
					FJoinType: "",
					FProtocolUser: "",
					FProtocolDate: "",
					FProtocolSDate: "",
					FProtocolEDate: "",
					FCarPlate: "",
					FCarUser: "",
					FEscort: "",
					FTransportType: "",
					FTransportRate: "",
					FDisposalOrg: "",
					FType: ""
				}
				this.pagedatas = data
				this.dialogVisible = true
			}
		}
	}
</script>

<style>
</style>
