<template>
	<div style="margin: 5px;">
		<div>
			<el-descriptions :border="true" :column="3">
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
					<el-date-picker style="width: 200px;" v-model="pagedata.FDate"  format="yyyy-MM-dd" value-format="yyyy-MM-dd"  type="date" placeholder="选择日期">
					</el-date-picker>
					<!-- <el-input v-model="pagedata.FCode" style="width: 200px;">
				
					</el-input> -->
				</el-descriptions-item>
				<el-descriptions-item>
					<template slot="label">
						创建人
					</template>
					<el-input v-model="pagedata.FCreatorId" disabled style="width: 200px;">

					</el-input>
				</el-descriptions-item>
				<el-descriptions-item>
					<template slot="label">
						创建日期
					</template>
					<el-input v-model="pagedata.FCreateDate" format="yyyy-MM-dd" value-format="yyyy-MM-dd" disabled style="width: 200px;">

					</el-input>
				</el-descriptions-item>
				<el-descriptions-item>
					<template slot="label">
						修改人
					</template>
					<el-input v-model="pagedata.FModifierId" disabled style="width: 200px;">

					</el-input>
				</el-descriptions-item>
				<el-descriptions-item>
					<template slot="label">
						修改日期
					</template>
					<el-input v-model="pagedata.FModifyDate"  format="yyyy-MM-dd" value-format="yyyy-MM-dd"  disabled style="width: 200px;">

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
			</el-descriptions>
		</div>
		<div style="margin-top: 5px;">
			<div>
				<el-button @click="methods_Entry_ADD">新增行</el-button>
				<el-button @click="methods_Entry_DEL">删除行</el-button>
			</div>
			<el-table :data="pagedata.FEntry" height="300px" max-height="300px" @selection-change="handleSelectionChange">
				<el-table-column type="selection"></el-table-column>
				<el-table-column type="index" label="序号"></el-table-column>
				<el-table-column label="医疗机构" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" disabled @click.native="methods_yljgclick(scope)"
							:value="computed_FMedical(scope.row)" placeholder="请输入医疗机构">
						</el-input>
					</template>
				</el-table-column>
				<el-table-column label="感染性" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.Fgrxkg" placeholder="请输入医疗机构"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="损伤性" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.Fsxxkg" placeholder="请输入损伤性"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="病理性" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.Fblxkg" placeholder="请输入病理性"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="药物性" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.Fywxkg" placeholder="请输入药物性"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="化学性" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.Fhxxkg" placeholder="请输入化学性"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="登记卡重量" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.Fdjkzl" placeholder="请输入登记卡重量"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="磅单重量" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.Fbdzl" placeholder="请输入磅单重量"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="收集家数" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.Fsjjs" placeholder="请输入收集家数"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="车次" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.Fcc" placeholder="请输入车次"></el-input>
					</template>
				</el-table-column>
			</el-table>
			<div>
				<el-button type="primary" @click="methods_Submit">保存</el-button>
				<!-- <el-button>取消</el-button> -->
			</div>
		</div>
		<el-drawer :visible.sync="drawer" :append-to-body="true" title="医疗机构">
			<el-form style="margin-left: 10px;" inline>
				<el-form-item label="条件">

				</el-form-item>
				<el-form-item label="机构名称:">
					<el-input v-model="mechanismQuery.Name"></el-input>
				</el-form-item>
				<el-form-item>
					<el-button icon="el-icon-search" type="primary">搜索</el-button>
				</el-form-item>
			</el-form>
			<el-table :data="mechanismData" @row-dblclick="methods_rowdbclick">
				<el-table-column label="名称" prop="FName"></el-table-column>
				<el-table-column label="编码" prop="FNumber"></el-table-column>
				<!-- <el-table-column label="编码"></el-table-column> -->
			</el-table>
		</el-drawer>
	</div>
</template>

<script>
	import store from './../../../store'
	export default {
		name: 'YxCCSjdjEdit',
		props: {
			FID: {
				type: Number,
				default: 0
			},
			pagedata: {
				type: Object,
				default: {}
			}
		},
		data() {
			return {
				drawer: false,
				// pagedata: {
				// 	FID: '',
				// 	FBillNo: '',
				// 	FDate: '',
				// 	FCreatorId: '',
				// 	FCreateDate: '',
				// 	FModifierId: '',
				// 	FModifyDate: '',
				// 	FCarPlate: '',
				// 	FCarUser: '',
				// 	FEscort: '',
				// 	FEntry: [{
				// 		FMedicalOrgID: '',
				// 		Fgrxkg: '',
				// 		Fsxxkg: '',
				// 		Fblxkg: '',
				// 		Fywxkg: '',
				// 		Fhxxkg: '',
				// 		Fdjkzl: '',
				// 		Fbdzl: '',
				// 		Fsjjs: '',
				// 		Fcc: '',

				// 	}]
				// },
				mechanismQuery: {
					Name: ''
				},
				mechanismData: [{
					FID: '111',
					FNumber: '测试',
					FName: '测试'
				}],
				rowclickindex:0,
				multipleSelection:[],
			}
		},
		methods: {
			handleSelectionChange(val){
				this.multipleSelection = val;
			},
			methods_yljgclick(row) {
				// console.log(row.$index)
				// console.log(row)
				this.rowclickindex=row.$index
				this.drawer = true
			},
			methods_rowdbclick(row, column, event) {
				console.log(JSON.stringify(row), JSON.stringify(column), JSON.stringify(event))
				this.pagedata.FEntry[this.rowclickindex].FMedicalOrgID=row.FID
				this.drawer=false
			},
			methods_Entry_ADD() {
				let entry = {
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
				}
				this.pagedata.FEntry.push(entry)
			},
			methods_Entry_DEL(){
				for(let i=0;i<this.multipleSelection.length;i++)
				{
					let index= this.pagedata.FEntry.findIndex(x=>x==this.multipleSelection[i])
					console.log(index)
					// del.push(index)
					this.pagedata.FEntry.splice(index,1)
				}
			},
			methods_Submit(){
				console.log(store.getters)
				let data=this.pagedata
				let date=new Date();
				data.FCreateDate=date.toLocaleString()
				data.FModifyDate=date.toLocaleString()
				this.$emit('SaveClick', data)
			},
		},
		computed:{
			computed_FMedical(){
				return function(row){
					console.log(row)
					if(!row.FMedicalOrgID||row.FMedicalOrgID=='')
					{
						return ''
					}
					let data=this.mechanismData
					let index= data.findIndex(x=>x.FID==row.FMedicalOrgID)
					return data[index].FName
				}
			}
		}
	}
</script>

<style>
</style>
