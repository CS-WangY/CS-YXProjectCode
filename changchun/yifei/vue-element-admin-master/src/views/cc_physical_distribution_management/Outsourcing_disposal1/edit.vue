<template>
	<div>
		<div>
			<el-descriptions :border="true" :column="4">
				<el-descriptions-item>
					<template slot="label">
						单据编号
					</template>
					<el-input v-model="pagedata.FBillNo" style="width: 200px;">

					</el-input>
				</el-descriptions-item>
				<el-descriptions-item>
					<template slot="label">
						日期
					</template>
					<el-date-picker style="width: 200px;"  format="yyyy-MM-dd" value-format="yyyy-MM-dd"  v-model="pagedata.FDate" type="date" placeholder="选择日期">
					</el-date-picker>
					<!-- <el-input v-model="pagedata.FCode" style="width: 200px;">
				
					</el-input> -->
				</el-descriptions-item>
				<el-descriptions-item>
					<template slot="label">
						创建人
					</template>
					<el-input v-model="pagedata.FCreatorId" style="width: 200px;">

					</el-input>
				</el-descriptions-item>
				<el-descriptions-item>
					<template slot="label">
						创建日期
					</template>
					<el-input v-model="pagedata.FCreateDate" style="width: 200px;">

					</el-input>
				</el-descriptions-item>
				<el-descriptions-item>
					<template slot="label">
						修改人
					</template>
					<el-input v-model="pagedata.FModifierId" style="width: 200px;">

					</el-input>
				</el-descriptions-item>
				<el-descriptions-item>
					<template slot="label">
						修改日期
					</template>
					<el-input v-model="pagedata.FModifyDate" style="width: 200px;">

					</el-input>
				</el-descriptions-item>
				<el-descriptions-item>
					<template slot="label">
						车牌号
					</template>
					<el-input v-model="pagedata.FCarPlate" style="width: 200px;">

					</el-input>
				</el-descriptions-item>
				<el-descriptions-item>
					<template slot="label">
						司机
					</template>
					<el-input v-model="pagedata.FCarUser" style="width: 200px;">

					</el-input>
				</el-descriptions-item>
				<el-descriptions-item>
					<template slot="label">
						押运员
					</template>
					<el-input v-model="pagedata.FEscort" style="width: 200px;">

					</el-input>
				</el-descriptions-item>
				<!-- <el-descriptions-item>
					<template slot="label">
						单据类型
					</template>
					<el-select v-model="pagedata.FType">
						<el-option label="1" value="1"></el-option>
						<el-option label="2" value="2"></el-option>
					</el-select>
				</el-descriptions-item> -->
			</el-descriptions>

		</div>
		<div>
			<div>
				<el-button @click="methods_addEntry">新增行</el-button>
				<el-button @click="methods_DelEntry">删除行</el-button>
			</div>
			<el-table :data="pagedata.FEntity" height="300px" max-height="300px" @selection-change="handleSelectionChange">
				<el-table-column type="selection"></el-table-column>
				<el-table-column type="index"></el-table-column>
				<el-table-column label="联单发起日期" width="180px">
					<template slot-scope="scope">
						<el-date-picker type="date"  format="yyyy-MM-dd" value-format="yyyy-MM-dd"  style="width: 170px;" v-model="scope.row.FSDate"
							placeholder="选择联单发起日期"></el-date-picker>
					</template>
				</el-table-column>
				<el-table-column label="序号" width="180px">
					<template slot-scope="scope">
						{{scope.row.FSEQ}}
					</template>
				</el-table-column>
				<el-table-column label="纸质联单编号" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.FBillNo"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="移出人名称" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.FUserName"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="移出人所在县（市）区" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.FAddress"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="移出人类别" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.FMoveType"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="废物名称" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.FScrapsName"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="废物代码" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.FScrapsCode"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="联单填写重量（吨）" width="180px">
					<template slot-scope="scope">
						<!-- <el-input v-model="scope.row.FZL"></el-input> -->
						<el-input-number style="width: 170px;" v-model="scope.row.FZL"></el-input-number>
					</template>
				</el-table-column>
				<el-table-column label="承运方名称" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.FCYFNAME"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="处置方名称" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.FCZFNAME"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="处置单位入场时间" width="180px">
					<template slot-scope="scope">
						<!-- <el-input v-model="scope.row.FCZDWDATE"></el-input> -->
						<el-date-picker type="date"  format="yyyy-MM-dd" value-format="yyyy-MM-dd"  style="width: 170px;" v-model="scope.row.FCZDWDATE">
						</el-date-picker>
					</template>
				</el-table-column>
				<el-table-column label="承运车辆车牌号" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.FCYCLCPH"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="处置单位入场复秤重量（吨）" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.FRCZL"></el-input>
					</template>
				</el-table-column>
			</el-table>
		</div>
	</div>
</template>

<script>
	export default {
		name: 'YxCCWwczEdit',
		props: {
			FID: {
				type: Number,
				default: 0
			}
		},
		data() {
			return {
				pagedata: {
					FBillNo: "",
					FDate: "",
					FCreatorId: "",
					FCreateDate: "",
					FModifierId: "",
					FModifyDate: "",
					FCarPlate: "",
					FCarUser: "",
					FEscort: "",
					FType: "",
					FEntity: [{
						FEntryID: '',
						FID: '',
						FSDate: '',
						FSEQ: 1,
						FBillNo: '',
						FUserName: '',
						FAddress: '',
						FMoveType: '',
						FScrapsName: '',
						FScrapsCode: '',
						FZL: '',
						FCYFNAME: '',
						FCZFNAME: '',
						FCZDWDATE: '',
						FCYCLCPH: '',
						FRCZL: '',

					}]
				},
				addentry: {
					FEntryID: '',
					FID: '',
					FSDate: '',
					FSEQ: 1,
					FBillNo: '',
					FUserName: '',
					FAddress: '',
					FMoveType: '',
					FScrapsName: '',
					FScrapsCode: '',
					FZL: '',
					FCYFNAME: '',
					FCZFNAME: '',
					FCZDWDATE: '',
					FCYCLCPH: '',
					FRCZL: '',
				},
				multipleSelection:[],
			}
		},
		methods:{
			methods_addEntry()
			{
				let max=this.pagedata.FEntity[0].FSEQ
				for(let i=0;i<this.pagedata.FEntity.length;i++)
				{
					if(this.pagedata.FEntity[i].FSEQ>max)
					{
						max=this.pagedata.FEntity[i].FSEQ
					}
				}
				let adddata={
					FEntryID: '',
					FID: '',
					FSDate: '',
					FSEQ: 1,
					FBillNo: '',
					FUserName: '',
					FAddress: '',
					FMoveType: '',
					FScrapsName: '',
					FScrapsCode: '',
					FZL: '',
					FCYFNAME: '',
					FCZFNAME: '',
					FCZDWDATE: '',
					FCYCLCPH: '',
					FRCZL: '',
				}
				adddata.FSEQ=max+1
				console.log(max,adddata.FSEQ)
				this.pagedata.FEntity.push(adddata)
			},
			handleSelectionChange(val)
			{
				this.multipleSelection = val;
				console.log(this.multipleSelection)
			},
			methods_DelEntry()
			{
				// let del=[]
				for(let i=0;i<this.multipleSelection.length;i++)
				{
					let index= this.pagedata.FEntity.findIndex(x=>x==this.multipleSelection[i])
					console.log(index)
					// del.push(index)
					this.pagedata.FEntity.splice(index,1)
				}
				
			},
		}
	}
</script>

<style>
</style>
