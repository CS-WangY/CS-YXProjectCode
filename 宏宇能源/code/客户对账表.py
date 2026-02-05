from Newtonsoft.Json.Linq import *
from Newtonsoft.Json import *
from System.Linq import *
from System.Collections.Generic import *
from System import *
from Kingdee.BOS.App.Data import *
from Kingdee.BOS.Core.Metadata import *
from Kingdee.BOS.Core.Report import *
from Kingdee.BOS.Core import *
from Kingdee.BOS.ServiceHelper import *
from Kingdee.BOS.JSON import *
from Kingdee.BOS import *
import clr

clr.AddReference("System")
clr.AddReference("System.Core")
clr.AddReference("Kingdee.BOS")
clr.AddReference("Kingdee.BOS.Core")
clr.AddReference("Kingdee.BOS.DataEntity")
clr.AddReference("Kingdee.BOS.Contracts")
clr.AddReference("Kingdee.BOS.App")
clr.AddReference("Kingdee.BOS.ServiceHelper")
clr.AddReference("Newtonsoft.Json")


_orgid = ""
_date = ""
_dateto = ""
_custnumber = ""
_custnumberto = ""
_tableName = ""

_fye = 0


def Initialize():
    this.ReportProperty.ReportType = ReportType.REPORTTYPE_NORMAL  # 树形报表
    this.ReportProperty.IsGroupSummary = True
    this.ReportProperty.PrimaryKeyFieldName = "FBILLNO"
    this.ReportProperty.ReportName = LocaleValue("客户对账单帐表")
    this.IsCreateTempTableByPlugin = True  # 临时表取数


def GetReportTitles(Filter):
    reportTitles = ReportTitles()
    custFilter = Filter.FilterParameter.CustomFilter  # 获取过滤框的数据包
    orgObj = custFilter["FOrgId"]  # 获取组织
    beginDate = str(custFilter["FDate"])  # 获取开始日期
    EndDate = str(custFilter["FDateTo"])  # 获取结束日期
    custname = custFilter["FCUSTID"]
    custtoname = custFilter["FCUSTIDTO"]
    if (orgObj != None):
        reportTitles.AddTitle("F_HYNY_Text", orgObj["Name"])
        reportTitles.AddTitle("FDateH", beginDate)
        reportTitles.AddTitle("FDateTo", EndDate)
        reportTitles.AddTitle("F_HYNY_Text1", custname["Name"])
        reportTitles.AddTitle("F_HYNY_Text11", custtoname["Name"])
        return reportTitles


def BuilderReportSqlAndTempTable(filters, tableName):
    # raise Exception(JsonConvert.SerializeObject(filters["FilterParameter"]))
    global _orgid
    global _date
    global _dateto
    global _custid
    global _custidto
    global _tableName
    _orgid = str(filters.FilterParameter.CustomFilter["FOrgId_Id"])
    _date = str(filters.FilterParameter.CustomFilter["FDate"])
    _dateto = str(filters.FilterParameter.CustomFilter["FDateTo"])
    _custid = filters.FilterParameter.CustomFilter["FCUSTID"]
    _custidto = filters.FilterParameter.CustomFilter["FCUSTIDTO"]
    _tableName = tableName

    # _title = ReportTitles()
    # _title.AddTitle("FOrgId",_orgid)
    # _title.AddTitle("FDateH", _date)
    # _title.AddTitle("FDateTo", _dateto)
    # _title.AddTitle("FCUSTIDH", str(filters.FilterParameter.CustomFilter["FCUSTID_Id"]))
    # _title.AddTitle("FCUSTIDTO", str(filters.FilterParameter.CustomFilter["FCUSTIDTO_Id"]))

    if _custid == None:
        raise Exception("请选择客户！")
    _custnumber = _custid["Number"]
    _custnumberto = _custidto["Number"]
    _sql = "select FCUSTID,FNUMBER from T_BD_CUSTOMER where FUSEORGID={0} and FNUMBER between '{1}' and '{2}'".format(
        _orgid, _custnumber, _custnumberto)
    _dataSet = DBServiceHelper.ExecuteDynamicObject(this.Context, _sql)
    if _dataSet == None and _dataSet.Count <= 0:
        return

    _eRows = {
        "FIDENTITYID": "bigint IDENTITY(1,1) NOT NULL",
        "FDate": "datetime NULL",
        "FBillNo": "varchar(MAX) NULL",
        "Fnote": "varchar(MAX) NULL",
        "FCPYS": "varchar(MAX) NULL",
        "FCPDJ": "varchar(MAX) NULL",
        "FCPHD": "varchar(MAX) NULL",
        "FCPGG": "varchar(MAX) NULL",
        "FSL": "numeric(18, 2) NULL",
        "FDJ": "numeric(18, 2) NULL",
        "FPPSL": "numeric(18, 2) NULL",
        "FPPJE": "numeric(18, 2) NULL",
        "FZX": "numeric(18, 4) NULL",
        "FSKJE": "numeric(18, 2) NULL",
        "FSKFLJE": "numeric(18, 2) NULL",
        "FSKDKJE": "numeric(18, 2) NULL",
        "FXSJE": "numeric(18, 2) NULL",
        "FYE": "numeric(18, 2) NULL",
        "FFHDZ": "varchar(MAX) NULL",
        "FCPH": "varchar(MAX) NULL",
        "FSJLXFS": "varchar(MAX) NULL"
    }
    createSql(_eRows)
    for i in range(0, _dataSet.Count):
        IstSqlStart(_dataSet[i]["FCUSTID"])
        IstSqlEntity(_dataSet[i]["FCUSTID"])


def createSql(_Rows):
    _kvl = ""
    _sql = ""
    try:
        for _key, _value in _Rows.items():
            _kvl += _key + " " + _value + ","
        _sql = "/*dialect*/CREATE TABLE {0}({1}) ON [PRIMARY]".format(
            _tableName, _kvl[:-1])
        DBServiceHelper.Execute(this.Context, _sql)
    except:
        raise Exception(_sql)


def InsertSql(_EntityRows):
    try:
        _sql = ""
        _kvl = ""
        _kvcol = ""
        for _key, _value in _EntityRows.items():
            _kvl += ("{0}" + " as " + _key + ",").format(_value)
            _kvcol += _key + ","
        _sql = "/*dialect*/insert into {1}({2}) select {0}".format(
            _kvl[:-1], _tableName, _kvcol[:-1])
        # raise Exception(JsonConvert.SerializeObject(_sql))
        DBServiceHelper.Execute(this.Context, _sql)
    except Exception as e:
        raise Exception(_sql)


def IstSqlStart(_custid):
    global _fye
    _fye = 0
    _sql = "/*dialect*/select FCUSTID,SUM(YSK) YSK,SUM(SKJE) SKJE,SUM(TKJE) TKJE,SUM(SKJE-YSK-TKJE) as YE from (" \
           " select t2.FCUSTID,ISNULL(t1.FBILLALLAMOUNT,0) as YSK,0 as SKJE,0 TKJE from T_SAL_ORDERFIN t1" \
           " left join T_SAL_ORDER t2 on t1.FID=t2.FID " \
           " where t2.FDOCUMENTSTATUS='C' and t2.FDATE < '{0}' and t2.FCUSTID={1} and FSALEORGID={2}" \
           " union all" \
           " select FCONTACTUNIT,0,ISNULL(FRECEIVEAMOUNTFOR,0),0 from T_AR_RECEIVEBILL where FDOCUMENTSTATUS='C' and FDATE < '{0}' and FCONTACTUNIT={1} and FSALEORGID={2}" \
           " union all" \
           " select FCONTACTUNIT,0,0,ISNULL(FREALREFUNDAMOUNTFOR,0) from T_AR_REFUNDBILL where FDOCUMENTSTATUS='C' and FDATE < '{0}' and FCONTACTUNIT={1} and FSALEORGID={2}" \
           ") _t1 group by FCUSTID" \
        .format(_date, _custid, _orgid)
    # raise Exception(_sql)
    _dataSet = DBServiceHelper.ExecuteDynamicObject(this.Context, _sql)
    if _dataSet != None and _dataSet.Count > 0:
        _fye = _dataSet[0]["YE"]
    # raise Exception(str(_fye))
    eRows = {
        "FDate": "NULL",
        "FBillNo": "''",
        "Fnote": "'期初余额'",
        "FCPYS": "''",
        "FCPDJ": "''",
        "FCPHD": "''",
        "FCPGG": "''",
        "FSL": "0",
        "FDJ": "0",
        "FPPSL": "0",
        "FPPJE": "0",
        "FZX": "0",
        "FSKJE": "0",
        "FSKFLJE": "0",
        "FSKDKJE": "0",
        "FXSJE": "0",
        "FYE": _fye,
        "FFHDZ": "''",
        "FCPH": "''",
        "FSJLXFS": "''"
    }
    InsertSql(eRows)


def IstSqlEntity(_custid):
    _sql = "/*dialect*/select * from (" \
        " select tx.FCUSTID,tx.FDATE,tx.FBILLNO" \
        " ,t1.FMATERIALID,ISNULL(t5.FDATAVALUE,'') as cpys,ISNULL(t3.FDATAVALUE,'') as cpdj,ISNULL(t4.FDATAVALUE,'') as cphd,ISNULL(t6.FDATAVALUE,'')+'*'+cast(cast(tm.F_WJJT_TEXT2 as decimal(18,0)) as varchar) as cpgg" \
        " ,t1.FNOTE" \
        " ,t1.FQTY,txf.FTAXPRICEX as FTAXPRICE" \
        " ,t1.F_WJJT_INTEGER as ppsl,t1.F_HYNY_AMOUNT as ppje" \
        " ,t1.F_HYNY_DECIMAL1-(t1.F_WJJT_INTEGER*t1.F_HYBL_DECIMAL2) as jezx" \
        " ,0 as FREALRECAMOUNTFOR" \
        " ,0 as FSKFLJE,0 as FSKDKJE" \
        " ,txf.FTAXPRICEX*(t1.F_HYNY_DECIMAL1-(t1.F_WJJT_INTEGER*t1.F_HYBL_DECIMAL2)) as FALLAMOUNT" \
        " ,0 as FYE" \
        " ,tx.F_WJJT_TEXT2 as fhdz" \
        " ,tx.F_WJJT_TEXT1 as ch" \
        " ,tx.F_WJJT_TEXT	as sjlxfs" \
        " from" \
        " T_SAL_XORDERENTRY t1" \
        " left join T_SAL_XORDERENTRY_F txf on t1.FENTRYID=txf.FENTRYID" \
        " left join T_SAL_XORDER tx on t1.FID=tx.FID" \
        " left join T_BD_MATERIAL tm on t1.FMATERIALID=tm.FMATERIALID" \
        " left join T_BAS_ASSISTANTDATAENTRY_L t5 on tm.F_HYBL_ASSISTANT31=t5.FENTRYID" \
        " left join T_BAS_ASSISTANTDATAENTRY_L t3 on tm.F_HYBL_ASSISTANT33=t3.FENTRYID" \
        " left join T_BAS_ASSISTANTDATAENTRY_L t4 on tm.F_HYBL_ASSISTANT3=t4.FENTRYID" \
        " left join T_BAS_ASSISTANTDATAENTRY_L t6 on tm.F_HYBL_ASSISTANT34=t6.FENTRYID" \
        " where tx.FDATE between '{0}' and '{1}'" \
        " and tx.FDOCUMENTSTATUS='C'" \
        " and t1.FENTRYID =(select MAX(_t1.FENTRYID) from T_SAL_XORDERENTRY as _t1 where _t1.FPKIDX=t1.FPKIDX group by _t1.FPKIDX )" \
        " and tx.FCUSTID={2}" \
        " union all" \
        " select tx.FCUSTID,tx.FDATE,tx.FBILLNO" \
        " ,t1.FMATERIALID,ISNULL(t5.FDATAVALUE,'') as cpys,ISNULL(t3.FDATAVALUE,'') as cpdj,ISNULL(t4.FDATAVALUE,'') as cphd,ISNULL(t6.FDATAVALUE,'')+'*'+cast(cast(tm.F_WJJT_TEXT2 as decimal(18,0)) as varchar) as cpgg" \
        " ,t1.FNOTE" \
        " ,t1.FQTYX*-1 as FQTY,txf.FTAXPRICEX as FTAXPRICE" \
        " ,t1.F_WJJT_INTEGER*-1 as ppsl,t1.F_HYNY_AMOUNT*-1 as ppje" \
        " ,(t1.F_HYNY_DECIMAL1-(t1.F_WJJT_INTEGER*t1.F_HYBL_DECIMAL2))*-1 as jezx" \
        " ,0" \
        " ,0 as FSKFLJE,0 as FSKDKJE" \
        " ,(txf.FTAXPRICEX*(t1.F_HYNY_DECIMAL1-(t1.F_WJJT_INTEGER*t1.F_HYBL_DECIMAL2)))*-1 as FALLAMOUNT" \
        " ,0" \
        " ,tx.F_WJJT_TEXT2" \
        " ,tx.F_WJJT_TEXT1" \
        " ,tx.F_WJJT_TEXT" \
        " from" \
        " T_SAL_XORDERENTRY t1" \
        " left join T_SAL_XORDERENTRY_F txf on t1.FENTRYID=txf.FENTRYID" \
        " left join T_SAL_XORDER tx on t1.FID=tx.FID" \
        " left join T_BD_MATERIAL tm on t1.FMATERIALID=tm.FMATERIALID" \
        " left join T_BAS_ASSISTANTDATAENTRY_L t5 on tm.F_HYBL_ASSISTANT31=t5.FENTRYID" \
        " left join T_BAS_ASSISTANTDATAENTRY_L t3 on tm.F_HYBL_ASSISTANT33=t3.FENTRYID" \
        " left join T_BAS_ASSISTANTDATAENTRY_L t4 on tm.F_HYBL_ASSISTANT3=t4.FENTRYID" \
        " left join T_BAS_ASSISTANTDATAENTRY_L t6 on tm.F_HYBL_ASSISTANT34=t6.FENTRYID" \
        " where tx.FDATE between '{0}' and '{1}'" \
        " and tx.FDOCUMENTSTATUS='C'" \
        " and t1.FENTRYID =(select MAX(_t1.FENTRYID) from T_SAL_XORDERENTRY as _t1 where _t1.FPKIDX=t1.FPKIDX group by _t1.FPKIDX )" \
        " and tx.FCUSTID={2}" \
        " union all" \
        " select tb.FCUSTID,tb.FDATE,tb.FBILLNO" \
        " ,t1.FMATERIALID,ISNULL(t5.FDATAVALUE,'') as cpys,ISNULL(t3.FDATAVALUE,'') as cpdj,ISNULL(t4.FDATAVALUE,'') as cphd,ISNULL(t6.FDATAVALUE,'')+'*'+cast(cast(tm.F_WJJT_TEXT2 as decimal(18,0)) as varchar) as cpgg" \
        " ,t1.FNOTE" \
        " ,ISNULL(txb.FQTYX,t1.FQTY) as FQTY" \
        " ,ISNULL(txbf.FTAXPRICEX,tof.FTAXPRICE) as FTAXPRICE" \
        " ,t1.F_WJJT_INTEGER as ppsl,t1.F_HYNY_AMOUNT as ppje" \
        " ,t1.F_HYNY_DECIMAL1-(t1.F_WJJT_INTEGER*t1.F_HYBL_DECIMAL2) as jezx" \
        " ,0 as FREALRECAMOUNTFOR" \
        " ,0 as FSKFLJE,0 as FSKDKJE" \
        " ,tof.FALLAMOUNT" \
        " ,0 as FYE" \
        " ,tb.F_WJJT_TEXT2 as fhdz" \
        " ,tb.F_WJJT_TEXT1 as ch" \
        " ,tb.F_WJJT_TEXT as sjlxfs" \
        " from T_SAL_ORDERENTRY t1" \
        " left join T_SAL_ORDERENTRY_F tof on t1.FENTRYID=tof.FENTRYID" \
        " left join T_SAL_ORDER tb on t1.FID=tb.FID" \
        " left join T_BD_MATERIAL tm on t1.FMATERIALID=tm.FMATERIALID" \
        " left join T_BAS_ASSISTANTDATAENTRY_L t5 on tm.F_HYBL_ASSISTANT31=t5.FENTRYID" \
        " left join T_BAS_ASSISTANTDATAENTRY_L t3 on tm.F_HYBL_ASSISTANT33=t3.FENTRYID" \
        " left join T_BAS_ASSISTANTDATAENTRY_L t4 on tm.F_HYBL_ASSISTANT3=t4.FENTRYID" \
        " left join T_BAS_ASSISTANTDATAENTRY_L t6 on tm.F_HYBL_ASSISTANT34=t6.FENTRYID" \
        " left join T_SAL_XORDERENTRY txb on tof.FENTRYID = txb.FPKIDX" \
        " and txb.FENTRYID=(select max(t3.FPLANDELIVERYDATE) from T_SAL_XORDERENTRY t3 where t3.FENTRYID=txb.FENTRYID)" \
        " left join T_SAL_XORDERENTRY_F txbf on txb.FENTRYID = txbf.FENTRYID" \
        " and txb.FENTRYID=(select max(t3.FENTRYID) from T_SAL_XORDERENTRY_F t3 where t3.FENTRYID=txb.FENTRYID)" \
        " where tb.FDATE between '{0}' and '{1}'" \
        " and tb.FDOCUMENTSTATUS='C'" \
        " and tb.FCUSTID={2}" \
        " union all" \
        " select t2.FCONTACTUNIT,t2.FDATE,t2.FBILLNO" \
        " ,'','','','',''" \
        " ,case when t3n.FCAPTION='返利' then t3n.FCAPTION+':'+t2.FREMARK" \
        " when t3n.FCAPTION='调款' then t3n.FCAPTION+':'+t2.FREMARK" \
        " else t3n.FCAPTION end" \
        " ,0,0,0,0,0" \
        " ,t1.FREALRECAMOUNTFOR" \
        " ,case t2.F_HYNY_LX when '02' then t1.FREALRECAMOUNTFOR else 0 end as FSKFLJE" \
        " ,case t2.F_HYNY_LX when '01' then t1.FREALRECAMOUNTFOR else 0 end as FSKDKJE" \
        " ,0,0" \
        " ,'','',''" \
        " from" \
        " T_AR_RECEIVEBILLENTRY t1" \
        " left join T_AR_RECEIVEBILL t2 on t1.FID=t2.FID" \
        " left join T_META_FORMENUMITEM t3 on t2.F_HYNY_LX=t3.FVALUE" \
        " and t3.FID='672047db-f375-41f2-8bb0-f7d2bc61d118'" \
        " left join T_META_FORMENUMITEM_L t3n on t3.FENUMID=t3n.FENUMID" \
        " where t2.FDOCUMENTSTATUS='C'" \
        " and t2.FCONTACTUNIT={2}" \
        " and t2.FDATE between '{0}' and '{1}') _t1" \
        " order by FDATE,FBILLNO desc" \
        .format(_date, _dateto, _custid)
    # raise Exception(JsonConvert.SerializeObject(_sql))
    _dataSet = DBServiceHelper.ExecuteDynamicObject(this.Context, _sql)
    # raise Exception((JsonConvert.SerializeObject(_dataSet)))
    _sl = 0
    _pssl = 0
    _psje = 0
    _zx = 0
    _skje = 0
    _xsje = 0
    _eye = _fye
    for i in range(0, _dataSet.Count):
        _sk = _dataSet[i]["FREALRECAMOUNTFOR"]
        _xs = _dataSet[i]["FALLAMOUNT"]
        # raise Exception(str(_fye)+" "+str(_xs)+" "+str(_sk)+" "+str(_eye-_xs-_sk))
        _eye = _eye - _xs + _sk

        eRows = {
            "FDate": "'" + str(_dataSet[i]["FDATE"]) + "'",
            "FBillNo": "'" + _dataSet[i]["FBILLNO"] + "'",
            "Fnote": "'" + _dataSet[i]["FNOTE"] + "'",
            "FCPYS": "'" + _dataSet[i]["cpys"] + "'",
            "FCPDJ": "'" + _dataSet[i]["cpdj"] + "'",
            "FCPHD": "'" + _dataSet[i]["cphd"] + "'",
            "FCPGG": "'" + _dataSet[i]["cpgg"] + "'",
            "FSL": _dataSet[i]["FQTY"],
            "FDJ": _dataSet[i]["FTAXPRICE"],
            "FPPSL": _dataSet[i]["ppsl"],
            "FPPJE": _dataSet[i]["ppje"],
            "FZX": _dataSet[i]["jezx"],
            "FSKJE": _dataSet[i]["FREALRECAMOUNTFOR"],
            "FSKFLJE": _dataSet[i]["FSKFLJE"],
            "FSKDKJE": _dataSet[i]["FSKDKJE"],
            "FXSJE": _dataSet[i]["FALLAMOUNT"],
            "FYE": _eye,
            "FFHDZ": "'" + _dataSet[i]["fhdz"] + "'",
            "FCPH": "'" + _dataSet[i]["ch"] + "'",
            "FSJLXFS": "'" + _dataSet[i]["sjlxfs"] + "'"
        }
        _sl = _sl + _dataSet[i]["FQTY"]
        _pssl = _pssl + _dataSet[i]["ppsl"]
        _psje = _psje + _dataSet[i]["ppje"]
        _zx = _zx + _dataSet[i]["jezx"]
        _skje = _skje + _dataSet[i]["FREALRECAMOUNTFOR"]
        _xsje = _xsje + _dataSet[i]["FALLAMOUNT"]
        InsertSql(eRows)

    e_EndRows = {
        "FDate": "NULL",
        "FBillNo": "''",
        "Fnote": "'累计'",
        "FCPYS": "''",
        "FCPDJ": "''",
        "FCPHD": "''",
        "FCPGG": "''",
        "FSL": _sl,
        "FDJ": "0",
        "FPPSL": _pssl,
        "FPPJE": _psje,
        "FZX": _zx,
        "FSKJE": _skje,
        "FSKFLJE": "0",
        "FSKDKJE": "0",
        "FXSJE": _xsje,
        # "FYE": _fye,
        "FYE": "0",
        "FFHDZ": "''",
        "FCPH": "''",
        "FSJLXFS": "''"
    }
    InsertSql(e_EndRows)
    e_YEEndRows = {
        "FDate": "NULL",
        "FBillNo": "''",
        "Fnote": "'余额'",
        "FCPYS": "''",
        "FCPDJ": "''",
        "FCPHD": "''",
        "FCPGG": "''",
        "FSL": "0",
        "FDJ": "0",
        "FPPSL": "0",
        "FPPJE": "0",
        "FZX": "0",
        "FSKJE": "0",
        "FSKFLJE": "0",
        "FSKDKJE": "0",
        "FXSJE": "0",
        "FYE": _eye,
        # "FYE": "0",
        "FFHDZ": "''",
        "FCPH": "''",
        "FSJLXFS": "''"
    }
    InsertSql(e_YEEndRows)
