using Kingdee.BOS;
using Kingdee.BOS.App.Data;
using Kingdee.BOS.Core;
using Kingdee.BOS.Core.Metadata;
using Kingdee.BOS.Core.Metadata.ConvertElement.PlugIn;
using Kingdee.BOS.Core.Metadata.ConvertElement.PlugIn.Args;
using Kingdee.BOS.Core.Metadata.EntityElement;
using Kingdee.BOS.Core.SqlBuilder;
using Kingdee.BOS.Orm.DataEntity;
using Kingdee.BOS.ServiceHelper;
using Kingdee.BOS.Util;
using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Linq;
using System.Text;
//using Yx.Mining.Models;

namespace Yx.Mining.ConvertPlugIn
{

    [Description("其他入库单转其他入库单（金属)单据转换插件"), HotUpdate]
    public class OtherInStatementConvert : AbstractConvertPlugIn
    {        /// <summary>
             /// 单据下推完毕，结束下推前，触发本事件
             /// </summary>
             /// <param name="e"></param>
             /// <remarks>
             /// 重载此事件，以便在调试代码时，观察最终生成的数据包是否符合预期
             /// </remarks>
        public override void AfterConvert(Kingdee.BOS.Core.Metadata.ConvertElement.PlugIn.Args.AfterConvertEventArgs e)
        {

            base.AfterConvert(e);
            var billDynObjExs = e.Result.FindByEntityKey("FBillHead");//目标单 
            //var SourceEntry = e.SourceBusinessInfo.GetEntity("源单实体名");//源单

            //源循环
            foreach (var billDynObjEx in billDynObjExs)
            {
                //创建目标单据视图
                var tView = CreateView(e.TargetBusinessInfo.GetForm().Id);
                //单个单据数据包
                var billDynObj = billDynObjEx.DataEntity;
                //给模型设置数据包
                tView.Model.DataObject = billDynObj;

                //组织
                string FStockOrgId_Id = Convert.ToString(billDynObj["FStockOrgId_Id"]);

                //单据体
                DynamicObjectCollection entryDynObjs = billDynObj["STK_MISCELLANEOUSENTRY"] as DynamicObjectCollection;
                //新单据体集合
                List<Dictionary<string, object>> oNewList = new List<Dictionary<string, object>>();

                foreach (var item in entryDynObjs)
                {
                    //源单单号
                    string SRCBILLNO = Convert.ToString(item["SRCBILLNO"]);
                    //源单类型
                    string SRCBILLTYPEID = Convert.ToString(item["SRCBILLTYPEID"]);

                    //推送过来的关联关系
                    var FEntity_Link = item["FEntity_Link"] as Kingdee.BOS.Orm.DataEntity.DynamicObjectCollection;
                    //转换规则ID
                    string RuleId = Convert.ToString(FEntity_Link[0]["RuleId"]);
                    //源单ID
                    string SBillId = Convert.ToString(FEntity_Link[0]["SBillId"]);
                    //源单表名
                    string STableName = Convert.ToString(FEntity_Link[0]["STableName"]);
                    //源单明细ID
                    string SId = Convert.ToString(FEntity_Link[0]["SId"]);
                    //源单物料
                    string SRCMATERIALID_Id = Convert.ToString(item["MATERIALID_Id"]);
                    //源单计量单位
                    string SRCFUnitID_Id = Convert.ToString(item["FUnitID_Id"]);
                    //源单仓库
                    string SRCFSTOCKID_Id = Convert.ToString(item["FSTOCKID_Id"]);
                    //源单批号ID
                    string SRCLot_Id = Convert.ToString(item["Lot_Id"]);
                    //源单批号
                    string SRCLot_Text = Convert.ToString(item["Lot_Text"]);
                    //源单物料数量
                    decimal SRCFQty = Convert.ToDecimal(item["FQty"]);
                    //源单库存状态
                    string SRCFSTOCKSTATUSID = Convert.ToString(item["STOCKSTATUSID_Id"]);


                    if (!new System.Text.RegularExpressions.Regex(@"^[1-9]\d*$").IsMatch(SRCMATERIALID_Id)) continue;

                    //记得删除此段代码
                    #region 测试逻辑
                    {
                        Dictionary<string, object> oDict = new Dictionary<string, object>();

                        oDict.Add("FMATERIALID", SRCMATERIALID_Id);//新金属物料
                        oDict.Add("FUnitID", SRCFUnitID_Id);//计量单位
                        oDict.Add("FSTOCKID", SRCFSTOCKID_Id);//收货仓库
                        oDict.Add("FQty", SRCFQty / 2);//实收数量
                        if (new System.Text.RegularExpressions.Regex(@"^[1-9]\d*$").IsMatch(SRCLot_Id))
                        {
                            oDict.Add("FLOT", SRCLot_Id);//批号ID
                        }
                        oDict.Add("FSRCBILLNO", SRCBILLNO);//源单单号
                        oDict.Add("FSRCBILLTYPEID", SRCBILLTYPEID);//源单类型
                        oDict.Add("FSTOCKSTATUSID", SRCFSTOCKSTATUSID);//库存状态
                        oDict.Add("FBASEUNITID", SRCFUnitID_Id);//基本单位
                        oDict.Add("FBASEQTY", SRCFQty / 2);//实收数量(基本单位)

                        oDict.Add("FEntity_Link_FRuleId", RuleId);//转换规则ID
                        oDict.Add("FEntity_Link_FSTableName", STableName);//转换规则ID
                        oDict.Add("FEntity_Link_FSBillId", SBillId);//源单ID
                        oDict.Add("FEntity_Link_FSId", SId);//源单明细ID
                        oDict.Add("FEntity_Link_FBaseQtyOld", SRCFQty);//原始携带量
                        oDict.Add("FEntity_Link_FBaseQty", SRCFQty / 2);//修改携带量

                        oNewList.Add(oDict);
                        continue;
                    }
                    #endregion

                    #region 拆分逻辑
                    {
                        //TODO:验证单据是否已经下推过


                        //TODO:写抓取物料对应检验单子单据体数据的结果。
                        DynamicObjectCollection JYDMxs = null;


                        //是否有金属物料
                        if (JYDMxs.Count == 0 || JYDMxs.Count(x => Convert.ToInt32(x["IsSW"]) == 0) <= 0) continue;

                        //水分子
                        decimal Water = 0;
                        if (JYDMxs.Count(x => Convert.ToInt32(x["IsSW"]) == 1) > 0)
                        {
                            Water = Convert.ToDecimal(JYDMxs.First(x => Convert.ToInt32(x["IsSW"]) == 1)["FAmt"]);
                        }

                        //新行的值，金属物料
                        foreach (var jyd in JYDMxs.Where(x => Convert.ToInt32(x["IsSW"]) == 0))
                        {

                            string MATERIALID_Id = Convert.ToString(jyd["FMATERIALID1"]);
                            string FCk = Convert.ToString(jyd["FCk"]);
                            decimal FAmt = Convert.ToDecimal(jyd["FAmt"]);
                            string UnitFID = Convert.ToString(jyd["UnitFID"]);

                            string str = Convert.ToString(jyd["UnitNumber"]);
                            decimal UnitNumber = (string.IsNullOrWhiteSpace(str) || (!str.Trim().Equals("GJ", StringComparison.OrdinalIgnoreCase) && !str.Trim().Equals("KEE", StringComparison.OrdinalIgnoreCase))) ? 1 : (str.Trim().Equals("GJ", StringComparison.OrdinalIgnoreCase) ? 1000 : 1000000);
                            decimal FQty = (SRCFQty * (1 - Water / 100) * FAmt / 100) * UnitNumber;


                            Dictionary<string, object> oDict = new Dictionary<string, object>();

                            oDict.Add("FMATERIALID", MATERIALID_Id);//新金属物料
                            oDict.Add("FUnitID", UnitFID);//计量单位
                            oDict.Add("FSTOCKID", FCk);//收货仓库
                            oDict.Add("FQty", FQty);//实收数量
                            if (new System.Text.RegularExpressions.Regex(@"^[1-9]\d*$").IsMatch(SRCLot_Id))
                            {
                                oDict.Add("FLOT", SRCLot_Id);//批号ID
                            }
                            oDict.Add("FSRCBILLNO", SRCBILLNO);//源单单号
                            oDict.Add("FSRCBILLTYPEID", SRCBILLTYPEID);//源单类型
                            oDict.Add("FSTOCKSTATUSID", SRCFSTOCKSTATUSID);//库存状态
                            oDict.Add("FBASEUNITID", UnitFID);//基本单位
                            oDict.Add("FBASEQTY", FQty);//实收数量(基本单位)

                            oDict.Add("FEntity_Link_FRuleId", RuleId);//转换规则ID
                            oDict.Add("FEntity_Link_FSTableName", STableName);//转换规则ID
                            oDict.Add("FEntity_Link_FSBillId", SBillId);//源单ID
                            oDict.Add("FEntity_Link_FSId", SId);//源单明细ID
                            oDict.Add("FEntity_Link_FBaseQtyOld", SRCFQty);//原始携带量
                            oDict.Add("FEntity_Link_FBaseQty", FQty);//修改携带量

                            oNewList.Add(oDict);
                        }
                    }
                    #endregion
                }

                //清除原单据明细数据包
                tView.Model.DeleteEntryData("FEntity");

                //生成新的单据体及关联关系
                foreach (var Entry in oNewList.Select((x, i) => new { EntryMx = x, index = i }))
                {
                    //新建明细
                    tView.Model.CreateNewEntryRow("FEntity");
                    tView.Model.SetEntryCurrentRowIndex("FEntity", Entry.index);

                    //建立关联关系
                    tView.Model.CreateNewEntryRow("FEntity_Link");

                    //字段填值
                    foreach (var dict in Entry.EntryMx)
                    {
                        int i = dict.Key.IndexOf("FEntity_Link") > -1 ? 0 : Entry.index;
                        if (dict.Key.IndexOf("_Id") > -1)
                        {
                            tView.Model.SetItemValueByID(dict.Key, dict.Value, i);
                        }
                        else
                        {
                            tView.Model.SetValue(dict.Key, dict.Value, i);
                        }
                        tView.InvokeFieldUpdateService(dict.Key, i);
                    }
                    tView.UpdateView("FEntity");
                    tView.UpdateView("FEntity_Link");
                }
            }
        }
        /// <summary>
        /// 创建单据视图  FStockID
        /// </summary>
        /// <param name="ctx"></param>
        /// <param name="metaData"></param>
        /// <returns></returns>
        private Kingdee.BOS.Core.DynamicForm.IDynamicFormView CreateView(string formId)
        {
            Kingdee.BOS.Core.Metadata.FormMetadata metadata = Kingdee.BOS.ServiceHelper.FormMetaDataCache.GetCachedFormMetaData(this.Context, formId);
            var OpenParameter = CreateOpenParameter(this.Context, metadata);
            var Provider = metadata.BusinessInfo.GetForm().GetFormServiceProvider(true);
            string importViewClass = "Kingdee.BOS.Web.Import.ImportBillView,Kingdee.BOS.Web";
            Type type = Type.GetType(importViewClass);
            Kingdee.BOS.Core.DynamicForm.IDynamicFormView view = (Kingdee.BOS.Core.DynamicForm.IDynamicFormView)Activator.CreateInstance(type);
            ((Kingdee.BOS.Core.DynamicForm.IDynamicFormViewService)view).Initialize(OpenParameter, Provider);
            return view;
        }
        /// <summary>
        /// 创建输入参数
        /// </summary>
        /// <param name="ctx"></param>
        /// <param name="metaData"></param>
        /// <returns></returns>
        private Kingdee.BOS.Core.Bill.BillOpenParameter CreateOpenParameter(Kingdee.BOS.Context ctx, Kingdee.BOS.Core.Metadata.FormMetadata metaData)
        {
            Kingdee.BOS.Core.Metadata.FormElement.Form form = metaData.BusinessInfo.GetForm();
            Kingdee.BOS.Core.Bill.BillOpenParameter openPara = new Kingdee.BOS.Core.Bill.BillOpenParameter(form.Id, metaData.GetLayoutInfo().Id);

            openPara = new Kingdee.BOS.Core.Bill.BillOpenParameter(form.Id, string.Empty);
            openPara.Context = ctx;
            openPara.ServiceName = form.FormServiceName;
            openPara.PageId = Guid.NewGuid().ToString();

            // 单据
            openPara.FormMetaData = metaData;
            openPara.LayoutId = metaData.GetLayoutInfo().Id;

            // 操作相关参数
            openPara.Status = Kingdee.BOS.Core.Metadata.OperationStatus.ADDNEW;
            openPara.PkValue = null;
            openPara.CreateFrom = Kingdee.BOS.Core.Metadata.CreateFrom.Default;
            openPara.ParentId = 0;
            openPara.GroupId = "";
            openPara.DefaultBillTypeId = null;
            openPara.DefaultBusinessFlowId = null;
            // 修改主业务组织无须用户确认
            openPara.SetCustomParameter("ShowConfirmDialogWhenChangeOrg", false);

            // 插件
            List<Kingdee.BOS.Core.DynamicForm.PlugIn.AbstractDynamicFormPlugIn> plugins = form.CreateFormPlugIns();
            openPara.SetCustomParameter(Kingdee.BOS.Core.FormConst.PlugIns, plugins);

            return openPara;
        }
    }
}