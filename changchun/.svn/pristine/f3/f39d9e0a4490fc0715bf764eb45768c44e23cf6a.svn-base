<template>
	<div style="margin: 5px;">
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
					<!-- <el-input v-model="pagedata.FBillNo" style="width: 200px;">
				</el-input> -->
					<el-date-picker type="date" v-model="pagedata.FDate" style="width: 200px;"></el-date-picker>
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
					<el-date-picker type="date" v-model="pagedata.FCreateDate" style="width: 200px;"></el-date-picker>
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
					<el-date-picker type="date" v-model="pagedata.FModifyDate" style="width: 200px;"></el-date-picker>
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
		<div>
			<el-button>新增行</el-button>
			<el-button>删除行</el-button>
		</div>
		<div>
			<el-table :data="pagedata.FEntry" height="300px" max-height="300px">
				<el-table-column label="序号" type="index">

				</el-table-column>
				<el-table-column label="处置单位" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.FDisposalName"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="车牌号" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.FCarPlate"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="感染性" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.Fgrxkg"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="损伤性" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.Fsxxkg"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="病理性" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.Fblxkg"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="药物性" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.Fywxkg"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="化学性" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.Fhxxkg"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="移出单位" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.FMoveName"></el-input>
					</template>
				</el-table-column>
				<el-table-column label="移出单位区域" width="180px">
					<template slot-scope="scope">
						<el-input style="width: 170px;" v-model="scope.row.FMoveAddress"></el-input>
					</template>
				</el-table-column>
			</el-table>
		</div>
		<div>
			<el-button type="primary">
				保存
			</el-button>
		</div>
	</div>
</template>

<script>
	export default {
		name: 'YxCCThyEdit',
		props: {
			FID: {
				type: Number,
				default: 0
			}
		},
		data() {
			return {
				pagedata: {
					FID: '1',
					FBillNo: '1',
					FDate: '1',
					FCreatorId: '1',
					FCreateDate: '1',
					FModifierId: '1',
					FModifyDate: '1',
					FCarPlate: '1',
					FCarUser: '1',
					FEscort: '1',
					FEntry: [{
						FEntryID: '',
						FID: '',
						FSEQ: '',
						FDisposalName: '',
						FCarPlate: '',
						Fgrxkg: '',
						Fsxxkg: '',
						Fblxkg: '',
						Fywxkg: '',
						Fhxxkg: '',
						FMoveName: '',
						FMoveAddress: '',

					}]
				}
			}
		},
		methods: {

		}
	}
</script>

<style>
</style>
