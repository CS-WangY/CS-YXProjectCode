<template>
	<div>
		<!-- 头 -->
		<div>
			<div v-if="pageModel.bodyModel.length==1">
				<el-descriptions :column="RowGrid" :border="true">
				  <template v-for="item in pageModel.bodyModel[0].model">
				    <el-descriptions-item :span="item.grid">
				      <template slot="label">
				        {{ item.title }}
				      </template>
				      <!-- <component :is="ElInput"></component> -->
				      <el-input
				        v-if="item.type=='input'"
				        v-model="item.bindmodel"
				        style="width:100%"
				        :disabled="item.isdisable"
				        :placeholder="'请输入'+item.title"
				      />
				      <el-date-picker
				        v-else-if="item.type=='date'"
				        v-model="item.bindmodel"
				        :disabled="item.isdisable"
				        style="width:100%"
				        type="date"
				        placeholder="选择日期"
				      />
				      <el-select
				        v-else-if="item.type=='select'"
				        v-model="item.bindmodel"
				        :disabled="item.isdisable"
					filterable
				        style="width:100%"
				        :placeholder="'请选择'+item.title"
				        @change="methods_change"
				      >
				        <template v-for="(items,index) in item.option">
				          <el-option :value="items.value1" :label="items.label" />
				        </template>
				      </el-select>
				      <el-input-number min="0" v-else-if="item.type=='number'" v-model="item.bindmodel" :disabled="item.isdisable" style="width:100%" />
				    </el-descriptions-item>
				  </template>
				</el-descriptions>
			</div>
			<div v-else-if="pageModel.bodyModel.length>1">
				<el-tabs v-model="activeName">
					<template v-for="item in pageModel.bodyModel">
						<el-tab-pane :label="item.title" :name="item.title">
							<el-descriptions :column="RowGrid" :border="true">
							  <template v-for="item1 in item.model">
							    <el-descriptions-item :span="item1.grid">
							      <template slot="label">
							        {{ item1.title }}
							      </template>
							      <!-- <component :is="ElInput"></component> -->
							      <el-input
							        v-if="item1.type=='input'"
							        v-model="item1.bindmodel"
							        style="width:100%"
							        :disabled="item1.isdisable"
							        :placeholder="'请输入'+item1.title"
							      />
							      <el-date-picker
							        v-else-if="item1.type=='date'"
							        v-model="item1.bindmodel"
							        :disabled="item1.isdisable"
							        style="width:100%"
							        type="date"
							        placeholder="选择日期"
							      />
							      <el-select
							        v-else-if="item1.type=='select'"
							        v-model="item1.bindmodel"
							        :disabled="item1.isdisable"
								filterable
							        style="width:100%"
							        :placeholder="'请选择'+item1.title"
							        @change="methods_change"
							      >
							        <template v-for="(items,index) in item1.option">
							          <el-option :value="items.value1" :label="items.label" />
							        </template>
							      </el-select>
							      <el-input-number min="0" v-else-if="item1.type=='number'" v-model="item1.bindmodel" :disabled="item1.isdisable" style="width:100%" />
							    </el-descriptions-item>
							  </template>
							</el-descriptions>
						</el-tab-pane>
					</template>
				</el-tabs>
			</div>
		</div>
		<!-- 体 -->
		<div>
			
		</div>
	</div>
</template>

<script>
	export default{
		data(){
			return{
				activeName:'second'
				pageModel:{
					headModel:[
						{
							title:"",
							model:[
								
							]
						}
					],
					bodyModel:[
						{
							title:"",
							model:[
								
							]
						}
					]
				}
			}
		},
		methods:{
			
		}
	}
</script>

<style>
</style>