<template>
	<div>
		<el-descriptions :border="true">
			<el-descriptions-item>
				<template slot="label">
					编码
				</template>
				<el-input v-model="pagedata.FCode" style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					名称
				</template>
				<el-input v-model="pagedata.FName"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					日期
				</template>
				<!-- <el-input v-model="pagedata.FDate"style="width: 200px;">

				</el-input> -->
				<el-date-picker v-model="pagedata.FDate" format="yyyy-MM-dd" value-format="yyyy-MM-dd" style="width: 200px;" type="date"></el-date-picker>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					创建人
				</template>
				<el-input disabled v-model="pagedata.FCreatorId"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					创建日期
				</template>
				<!-- <el-input v-model="pagedata.FCreateDate"style="width: 200px;">

				</el-input> -->
				<el-date-picker disabled v-model="pagedata.FCreateDate"  format="yyyy-MM-dd" value-format="yyyy-MM-dd"  style="width: 200px;" type="date"></el-date-picker>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					修改人
				</template>
				<el-input disabled v-model="pagedata.FModifierId"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					修改日期
				</template>
				<!-- <el-input v-model="pagedata.FModifyDate"style="width: 200px;">

				</el-input> -->
				<el-date-picker disabled v-model="pagedata.FModifyDate"  format="yyyy-MM-dd" value-format="yyyy-MM-dd"  style="width: 200px;" type="date"></el-date-picker>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					地址
				</template>
				<el-input v-model="pagedata.FAddress"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					类别
				</template>
				<el-input v-model="pagedata.FMedicalType"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					机构联系人
				</template>
				<el-input v-model="pagedata.FContact"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					机构联系电话
				</template>
				<el-input v-model="pagedata.FPhone"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					年产量(吨)
				</template>
				<el-input v-model="pagedata.FYearOutputT"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					年产量(千克)
				</template>
				<el-input v-model="pagedata.FYearOutputK"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					实际处置量(吨)
				</template>
				<el-input v-model="pagedata.FDisposalVolT"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					实际处置量(千克)
				</template>
				<el-input v-model="pagedata.FDisposalVolK"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					联单方式
				</template>
				<el-input v-model="pagedata.FJoinType"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					处置协议签订人
				</template>
				<el-input v-model="pagedata.FProtocolUser"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					协议签订日期
				</template>
				<!-- <el-input v-model="pagedata.FProtocolDate"style="width: 200px;">

				</el-input> -->
				<el-date-picker v-model="pagedata.FProtocolDate"style="width: 200px;" type="date"></el-date-picker>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					协议开始日期
				</template>
				<!-- <el-input v-model="pagedata.FProtocolSDate"style="width: 200px;">

				</el-input> -->
				<el-date-picker v-model="pagedata.FProtocolSDate"style="width: 200px;" type="date"></el-date-picker>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					协议终止日期
				</template>
				<!-- <el-input v-model="pagedata.FProtocolEDate"style="width: 200px;">

				</el-input> -->
				<el-date-picker v-model="pagedata.FProtocolEDate"style="width: 200px;" type="date"></el-date-picker>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					车辆号牌
				</template>
				<el-input v-model="pagedata.FCarPlate"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					司机
				</template>
				<el-input v-model="pagedata.FCarUser"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					押运员
				</template>
				<el-input v-model="pagedata.FEscort"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					清运方式
				</template>
				<el-input v-model="pagedata.FTransportType"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					清运频次
				</template>
				<el-input v-model="pagedata.FTransportRate"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					处置单位
				</template>
				<el-input v-model="pagedata.FDisposalOrg"style="width: 200px;">

				</el-input>
			</el-descriptions-item>
			<el-descriptions-item>
				<template slot="label">
					机构处置类型
				</template>
				<el-input v-model="pagedata.FType"style="width: 200px;">

				</el-input>
			</el-descriptions-item>

		</el-descriptions>
		<el-button @click="methods_Submit">保存</el-button>
	</div>
</template>

<script>
	export default {
		name: 'YxCCEdit',
		props: {
			FID: {
				type: Number,
				default: 0
			},
			pagedata:{
				type:Object,
				default:{}
			}
		},
		data() {
			return {
				// pagedata: {
				// 	FID: "",
				// 	FCode: "",
				// 	FName: "",
				// 	FDate: "",
				// 	FCreatorId: "",
				// 	FCreateDate: "",
				// 	FModifierId: "",
				// 	FModifyDate: "",
				// 	FAddress: "",
				// 	FMedicalType: "",
				// 	FContact: "",
				// 	FPhone: "",
				// 	FYearOutputT: "",
				// 	FYearOutputK: "",
				// 	FDisposalVolT: "",
				// 	FDisposalVolK: "",
				// 	FJoinType: "",
				// 	FProtocolUser: "",
				// 	FProtocolDate: "",
				// 	FProtocolSDate: "",
				// 	FProtocolEDate: "",
				// 	FCarPlate: "",
				// 	FCarUser: "",
				// 	FEscort: "",
				// 	FTransportType: "",
				// 	FTransportRate: "",
				// 	FDisposalOrg: "",
				// 	FType: ""
				// }
			}
		},
		created() {
			let date=new Date();
			// console.log(date)
			this.pagedata.FDate= date.toLocaleString()
		},
		methods:{
			methods_Submit(){
				let date=new Date();
				// console.log(date)
				this.pagedata.FCreateDate= date.toLocaleString()
				this.pagedata.FModifyDate= date.toLocaleString()
				let data=this.pagedata
				this.$emit('SaveClick', data)
			}
		}
	}
</script>

<style>
</style>
