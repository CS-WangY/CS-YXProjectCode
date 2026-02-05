using Kingdee.BOS.App.Data;
using Kingdee.BOS.Contracts;
using Kingdee.BOS.Core.Enums;
using Kingdee.BOS.Core.Report;
using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace YX.HYNY.RPT
{
    [Description("物料收发汇总表")]
    [Kingdee.BOS.Util.HotUpdate]
    public class Ex_StockSummaryRpt : Kingdee.K3.SCM.App.Stock.Report.StockSummaryRpt
    {
        private string[] TempTableName;
        //public override ReportHeader GetReportHeaders(IRptParams filter)

        //{
        //    ReportHeader header = base.GetReportHeaders(filter);
        //    header.AddChild("FZDZKAMOUNT", new LocaleValue("整单折扣"));
        //    return header;

        //}
        //重写创建临时表方法
        public override void BuilderReportSqlAndTempTable(IRptParams filter, string tableName)
        {
            //创建临时表用于保存自己的数据
            IDBService dbservice = Kingdee.BOS.App.ServiceHelper.GetService<IDBService>();
            TempTableName = dbservice.CreateTemporaryTableName(this.Context, 1);
            string strTable = TempTableName[0];

            //调用基类方法，获取初步的查询结果
            base.BuilderReportSqlAndTempTable(filter, strTable);

            //对初步的查询结果处理，然后回填到默认的存放查询结果到临时表 
            StringBuilder sb = new StringBuilder();

            //未扩展之前,数据放在t1 strTable 采购订单执行明细表
            //关联订单 left join  t_PUR_POOrder  t2 ,单据编号 FBILLNO
            //再关联客户表 left join T_BD_CUSTOMER_L t3
            //中文 FLOCALEID=2052
            //转换字段 as F_PAEZ_Cust 
            //string strSql = @"/*dialect*/select t1.*,t3.FName as F_PAEZ_Cust
            //                    into {0}  from  {1} t1 left join  t_PUR_POOrder  t2 
            //                on t1.FBILLNO = t2.FBILLNO  left join T_BD_CUSTOMER_L t3 
            //                on t2.F_PAEZ_CustId=t3.FCUSTID and t3.FLOCALEID=2052";
            string BeginDate = filter.FilterParameter.CustomFilter["BeginDate"].ToString();
            string EndDate = filter.FilterParameter.CustomFilter["EndDate"].ToString();

            string strSql = @"/*dialect*/select t1.*
,t2.FDATAVALUE as Fcpdj
,t3.FDATAVALUE as Fcphd
,t4.FDATAVALUE as Fcpscx
,tm.F_WJJT_TEXT1 as dwzx
,tm.F_WJJT_DECIMAL as dpzx
,tm.F_WJJT_TEXT1*t_stock1.FREALQTY as FZX
,t_stock1.ppsl as FPPSL
,tm.F_WJJT_DECIMAL*t_stock1.ppsl as FPPZX
into {0} from {1} t1 
left join T_BD_MATERIAL tm on t1.FMATERIALID=tm.FMATERIALID
left join T_BAS_ASSISTANTDATAENTRY_L t2 on tm.F_HYBL_ASSISTANT33=t2.FENTRYID
left join T_BAS_ASSISTANTDATAENTRY_L t3 on tm.F_HYBL_ASSISTANT3=t3.FENTRYID
left join T_BAS_ASSISTANTDATAENTRY_L t4 on tm.F_HYBL_ASSISTANT1=t4.FENTRYID
left join (
select t1.FMATERIALID
,sum(t1.FREALQTY) as FREALQTY
,sum(t1.F_WJJT_INTEGER) as ppsl
from T_SAL_OUTSTOCKENTRY t1
left join T_SAL_OUTSTOCK  tb on t1.FID=tb.FID
where tb.FDOCUMENTSTATUS='C'
and tb.FDATE between '{2}' and '{3}'
group by t1.FMATERIALID
) t_stock1 on t1.FMATERIALID=t_stock1.FMATERIALID";
            

            sb.AppendFormat(strSql, tableName, strTable, beginDate, EndDate);
            DBUtils.Execute(this.Context, sb.ToString());
        }

        //public override List<Kingdee.BOS.Core.Report.SummaryField> GetSummaryColumnInfo(IRptParams filter)
        //{
        //    var result = base.GetSummaryColumnInfo(filter);
        //    result.Add(new Kingdee.BOS.Core.Report.SummaryField("FZDZKAMOUNT", BOSEnums.Enu_SummaryType.SUM));

        //    return result;
        //}


        public override void CloseReport()
        {
            //删除临时表
            if (TempTableName == null || TempTableName.Length == 0)
            {
                return;
            }

            IDBService dbservice = Kingdee.BOS.App.ServiceHelper.GetService<IDBService>();

            dbservice.DeleteTemporaryTableName(this.Context, TempTableName);

            base.CloseReport();
        }
    }
}
