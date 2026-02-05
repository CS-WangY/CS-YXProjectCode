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

from Kingdee.BOS import *
from Kingdee.BOS.JSON import *
from Kingdee.BOS.ServiceHelper import *
from Kingdee.BOS.Core import *
from Kingdee.BOS.Core.Report import *
from Kingdee.BOS.Core.Metadata import *
from Kingdee.BOS.App.Data import *
from System import *
from System.Collections.Generic import *
from System.Linq import *
from Newtonsoft.Json import *
from Newtonsoft.Json.Linq import *

_orgid=""
_date=""
_dateto=""
_custnumber=""
_custname=""
_custnumberto=""
_tableName=""

def Initialize():
    this.ReportProperty.ReportType = ReportType.REPORTTYPE_NORMAL  ##树形报表
    this.ReportProperty.IsGroupSummary = True
    this.ReportProperty.PrimaryKeyFieldName = "FCustCode"
    this.ReportProperty.ReportName = LocaleValue("客户账款余额表")
    this.IsCreateTempTableByPlugin = True  ##临时表取数
def GetReportTitles(Filter):
    reportTitles=ReportTitles()
    custFilter=Filter.FilterParameter.CustomFilter;#获取过滤框的数据包
    orgObj=custFilter["FOrgId"];#获取组织
    beginDate=str(custFilter["FDate"]);#获取开始日期
    EndDate=str(custFilter["FDateTo"]);#获取结束日期
    custname=custFilter["FCUSTID"]
    custtoname = custFilter["FCUSTIDTO"]
    if(orgObj<>None):
        reportTitles.AddTitle("F_HYNY_Text", orgObj["Name"])
        reportTitles.AddTitle("FDateH", beginDate)
        reportTitles.AddTitle("FDateTo", EndDate)
        if custname<>None:
            reportTitles.AddTitle("F_HYNY_Text1", custname["Name"])
        else:
            reportTitles.AddTitle("F_HYNY_Text1", "")
        if custtoname<>None:
            reportTitles.AddTitle("F_HYNY_Text11", custtoname["Name"])
        else:
            reportTitles.AddTitle("F_HYNY_Text11", "")
        return reportTitles

# def GetReportHeaders(filters):
#     header = ReportHeader()
#     header.AddChild("FCustCode", LocaleValue("客户代码"))
#     header.AddChild("FCustName", LocaleValue("客户名称"))
#     header.AddChild("FQCYE", LocaleValue("期初余额"))
#     header.AddChild("FSKJE", LocaleValue("资金回笼"))
#     header.AddChild("FXSJE", LocaleValue("销售额"))
#     header.AddChild("FJSZX", LocaleValue("结算重箱"))
#     header.AddChild("FDK", LocaleValue("调款"))
#     header.AddChild("FFL", LocaleValue("返利"))
#     header.AddChild("FYJ", LocaleValue("押金"))
#     header.AddChild("FTYJ", LocaleValue("退押金"))
#     header.AddChild("FYE", LocaleValue("余额"))
#     return header
def GetSummaryColumnInfo(Filter):
    lstfield = List[SummaryField]()
    lstfield.Add(SummaryField("FQCYE", Core.Enums.BOSEnums.Enu_SummaryType.SUM))
    lstfield.Add(SummaryField("FSKJE", Core.Enums.BOSEnums.Enu_SummaryType.SUM))
    lstfield.Add(SummaryField("FXSJE", Core.Enums.BOSEnums.Enu_SummaryType.SUM))
    lstfield.Add(SummaryField("FJSZX", Core.Enums.BOSEnums.Enu_SummaryType.SUM))
    lstfield.Add(SummaryField("FDK", Core.Enums.BOSEnums.Enu_SummaryType.SUM))
    lstfield.Add(SummaryField("FFL", Core.Enums.BOSEnums.Enu_SummaryType.SUM))
    lstfield.Add(SummaryField("FYJ", Core.Enums.BOSEnums.Enu_SummaryType.SUM))
    lstfield.Add(SummaryField("FTYJ", Core.Enums.BOSEnums.Enu_SummaryType.SUM))
    lstfield.Add(SummaryField("FYE", Core.Enums.BOSEnums.Enu_SummaryType.SUM))
    return lstfield


def BuilderReportSqlAndTempTable(filters, tableName):
    #raise Exception(JsonConvert.SerializeObject(filters["FilterParameter"]))
    global _orgid
    global _date
    global _dateto
    global _custid
    global _custidto
    global _tableName
    global _custnumber
    global _ywyName

    _orgid = str(filters.FilterParameter.CustomFilter["FOrgId_Id"])
    _date = str(filters.FilterParameter.CustomFilter["FDate"])
    _dateto = str(filters.FilterParameter.CustomFilter["FDateTo"])
    _custid = filters.FilterParameter.CustomFilter["FCUSTID"]
    _custidto = filters.FilterParameter.CustomFilter["FCUSTIDTO"]
    _tableName = tableName

    _sql=""
    if _custid == None:
        _sql = "/*dialect*/select t1.FCUSTID,t1.FNUMBER,t2.FNAME,t1.FSELLER,ISNULL(t3.FNAME,'') as FSELLERNAME from T_BD_CUSTOMER t1" \
               " left join T_BD_CUSTOMER_L t2 on t1.FCUSTID=t2.FCUSTID" \
               " left join V_BD_SALESMAN_L t3 on t1.FSELLER=t3.FSTAFFID" \
               " where t1.FUSEORGID={0}" \
               " and t1.FPRIMARYGROUP=194293" \
            .format(_orgid)
    else:
        _custnumber = _custid["Number"]
        _custnumberto = _custidto["Number"]
        _sql = "/*dialect*/select t1.FCUSTID,t1.FNUMBER,t2.FNAME,t1.FSELLER,ISNULL(t3.FNAME,'') as FSELLERNAME from T_BD_CUSTOMER t1" \
               " left join T_BD_CUSTOMER_L t2 on t1.FCUSTID=t2.FCUSTID" \
               " left join V_BD_SALESMAN_L t3 on t1.FSELLER=t3.FSTAFFID" \
               " where t1.FUSEORGID={0} and t1.FNUMBER between '{1}' and '{2}'"\
            .format(_orgid,_custnumber,_custnumberto)
    _dataSet = DBServiceHelper.ExecuteDynamicObject(this.Context, _sql)
    if _dataSet == None and _dataSet.Count <= 0:
        return
    _eRows = {
        "FIDENTITYID": "bigint IDENTITY(1,1) NOT NULL",
        "FYWYName": "varchar(MAX) NULL",
        "FCustCode": "varchar(MAX) NULL",
        "FCustName": "varchar(MAX) NULL",
        "FQCYE": "numeric(18, 2) NULL",
        "FSKJE": "numeric(18, 2) NULL",
        "FXSJE": "numeric(18, 2) NULL",
        "FJSZX": "numeric(18, 2) NULL",
        "FDK": "numeric(18, 2) NULL",
        "FFL": "numeric(18, 2) NULL",
        "FYJ": "numeric(18, 2) NULL",
        "FTYJ": "numeric(18, 2) NULL",
        "FYE": "numeric(18, 2) NULL"
    }
    createSql(_eRows)

    global _custname
    global _ywyName
    for i in range(0, _dataSet.Count):
        _ywyName = _dataSet[i]["FSELLERNAME"]
        _custnumber = _dataSet[i]["FNUMBER"]
        _custname = _dataSet[i]["FNAME"]
        IstSqlStart(_dataSet[i]["FCUSTID"])

def createSql(_Rows):
    _kvl = ""
    _sql = ""
    try:
        for _key, _value in _Rows.items():
            _kvl += _key+" "+_value+","
        _sql="/*dialect*/CREATE TABLE {0}({1}) ON [PRIMARY]".format(_tableName,_kvl[:-1])
        DBServiceHelper.Execute(this.Context, _sql)
    except:
        raise Exception(_sql)

def InsertSql(_EntityRows):
    try:
        _sql=""
        _kvl=""
        _kvcol=""
        for _key, _value in _EntityRows.items():
            _kvl+=("{0}"+" as "+_key+",").format(_value)
            _kvcol+=_key+","
        _sql = "/*dialect*/insert into {1}({2}) select {0}".format(_kvl[:-1],_tableName,_kvcol[:-1])
        #raise Exception(JsonConvert.SerializeObject(_sql))
        DBServiceHelper.Execute(this.Context, _sql)
    except Exception as e:
        raise Exception(_sql)

def IstSqlStart(_custid):
    _yskje=0
    _sql = "/*dialect*/select FCUSTID,SUM(YSK) YSK,SUM(SKJE) SKJE,SUM(TKJE) TKJE,SUM(SKJE-YSK-TKJE) as YE from (" \
           " select t2.FCUSTID,ISNULL(t1.FBILLALLAMOUNT,0) as YSK,0 as SKJE,0 TKJE from T_SAL_ORDERFIN t1" \
           " left join T_SAL_ORDER t2 on t1.FID=t2.FID " \
           " where t2.FDOCUMENTSTATUS='C' and t2.FDATE < '{0}' and t2.FCUSTID={1} and FSALEORGID={2}" \
           " union all" \
           " select FCONTACTUNIT,0,ISNULL(FRECEIVEAMOUNTFOR,0),0 from T_AR_RECEIVEBILL where FDOCUMENTSTATUS='C' and FDATE < '{0}' and FCONTACTUNIT={1} and FSALEORGID={2}" \
           " union all" \
           " select FCONTACTUNIT,0,0,ISNULL(FREALREFUNDAMOUNTFOR,0) from T_AR_REFUNDBILL where FDOCUMENTSTATUS='C' and FDATE < '{0}' and FCONTACTUNIT={1} and FSALEORGID={2}" \
           ") _t1 group by FCUSTID" \
        .format(_date, _custid,_orgid)
    _dataSet = DBServiceHelper.ExecuteDynamicObject(this.Context, _sql)
    if _dataSet != None and _dataSet.Count > 0:
        _yskje = _dataSet[0]["YE"]
    # 获取期初销售金额
    # _xsje=0
    # _sql = "select " \
    #        " isnull(sum(FALLAMOUNT),0) as FALLAMOUNT" \
    #        " from T_SAL_ORDERENTRY_F t1" \
    #        " left join T_SAL_ORDERENTRY tof on t1.FENTRYID=tof.FENTRYID" \
    #        " left join T_SAL_ORDER tb on tof.FID=tb.FID" \
    #        " where tb.FDOCUMENTSTATUS='C'" \
    #        " and tb.FCUSTID={0}" \
    #        " and FSALEORGID={1}" \
    #        " and tb.FDATE < '{2}'".format( _custid,_orgid,_date)
    # _dataSet = DBServiceHelper.ExecuteDynamicObject(this.Context, _sql)
    # if _dataSet != None and _dataSet.Count > 0:
    #     _xsje = _dataSet[0]["FALLAMOUNT"]
    #取本期收款
    _bqskje=0
    _sql = "/*dialect*/select *,FREALRECAMOUNTFOR-TKJE as FYE from (" \
           " select" \
           " isnull(sum(FREALRECAMOUNTFOR),0) as FREALRECAMOUNTFOR,0 as TKJE" \
           " from" \
           " T_AR_RECEIVEBILL t1" \
           " where t1.FDOCUMENTSTATUS='C'" \
           " and t1.FCONTACTUNIT={0}" \
           " and FSALEORGID={1}" \
           " and t1.F_HYNY_LX<>'01'" \
           " and t1.F_HYNY_LX<>'02'" \
           " and t1.FDATE between '{2}' and '{3}'" \
           " union all" \
           " select 0,isnull(sum(FREFUNDTOTALAMOUNTFOR),0) as TKJE from T_AR_REFUNDBILL  t1" \
           " where t1.FDOCUMENTSTATUS='C'" \
           " and t1.FCONTACTUNIT={0}" \
           " and FSALEORGID={1}" \
           " and t1.FDATE between '{2}' and '{3}'" \
           ") _t1"\
        .format(_custid,_orgid,_date, _dateto)
    _dataSet = DBServiceHelper.ExecuteDynamicObject(this.Context, _sql)
    if _dataSet != None and _dataSet.Count > 0:
        _bqskje = _dataSet[0]["FYE"]
    # 获取本期销售金额
    _bqxsje = 0
    _jszx=0
    _sql = "select " \
           " isnull(sum(FALLAMOUNT),0) as FALLAMOUNT" \
           ",sum(tof.F_HYNY_DECIMAL1-(tof.F_WJJT_INTEGER*tm.F_WJJT_DECIMAL)) as FJSZX" \
           " from T_SAL_ORDERENTRY_F t1" \
           " left join T_SAL_ORDERENTRY tof on t1.FENTRYID=tof.FENTRYID" \
           " left join T_BD_MATERIAL tm on tof.FMATERIALID=tm.FMATERIALID" \
           " left join T_SAL_ORDER tb on tof.FID=tb.FID" \
           " where tb.FDOCUMENTSTATUS='C'" \
           " and tb.FCUSTID={0}" \
           " and tb.FSALEORGID={1}" \
           " and tb.FDATE between '{2}' and '{3}'"\
        .format(_custid,_orgid,_date, _dateto)
    _dataSet = DBServiceHelper.ExecuteDynamicObject(this.Context, _sql)
    if _dataSet != None and _dataSet.Count > 0:
        _bqxsje = _dataSet[0]["FALLAMOUNT"]
        _jszx = _dataSet[0]["FJSZX"]
    #取本期调款收款
    _bqdkskje=0
    _sql = "select " \
           " isnull(sum(FREALRECAMOUNTFOR),0) as FREALRECAMOUNTFOR" \
           " from" \
           " T_AR_RECEIVEBILL t1" \
           " where t1.FDOCUMENTSTATUS='C'" \
           " and t1.FCONTACTUNIT={0}" \
           " and FSALEORGID={1}" \
           " and t1.F_HYNY_LX='01'" \
           " and t1.FDATE between '{2}' and '{3}'"\
        .format(_custid,_orgid,_date, _dateto)
    _dataSet = DBServiceHelper.ExecuteDynamicObject(this.Context, _sql)
    if _dataSet != None and _dataSet.Count > 0:
        _bqdkskje = _dataSet[0]["FREALRECAMOUNTFOR"]
    #取本期返利收款
    _bqflskje=0
    _sql = "select " \
           " isnull(sum(FREALRECAMOUNTFOR),0) as FREALRECAMOUNTFOR" \
           " from" \
           " T_AR_RECEIVEBILL t1" \
           " where t1.FDOCUMENTSTATUS='C'" \
           " and t1.FCONTACTUNIT={0}" \
           " and FSALEORGID={1}" \
           " and t1.F_HYNY_LX='02'" \
           " and t1.FDATE between '{2}' and '{3}'"\
        .format(_custid,_orgid,_date, _dateto)
    _dataSet = DBServiceHelper.ExecuteDynamicObject(this.Context, _sql)
    if _dataSet != None and _dataSet.Count > 0:
        _bqflskje = _dataSet[0]["FREALRECAMOUNTFOR"]

    _fye=_yskje
    _fzye=_fye - _bqxsje + _bqskje+_bqdkskje+_bqflskje
    eRows = {
        "FYWYName":"'"+_ywyName+"'",
        "FCustCode": "'"+_custnumber+"'",
        "FCustName": "'"+_custname+"'",
        "FQCYE": _fye,
        "FSKJE": _bqskje,
        "FXSJE": _bqxsje,
        "FJSZX": _jszx,
        "FDK": _bqdkskje,
        "FFL": _bqflskje,
        "FYJ": "0",
        "FTYJ": "0",
        "FYE": _fzye
    }
    InsertSql(eRows)
