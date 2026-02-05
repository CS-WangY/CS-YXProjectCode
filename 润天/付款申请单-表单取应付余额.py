# -*- coding: UTF-8 -*-
#付款申请单选客户时，带出应付款汇总表的当前余额数据
import clr
clr.AddReference("Kingdee.BOS")
clr.AddReference("Kingdee.BOS.Core")
clr.AddReference("Kingdee.BOS.ServiceHelper")
clr.AddReference("Kingdee.BOS.DataEntity")
clr.AddReference("Newtonsoft.Json")
# 添加对cloud插件开发的常用组件的引用
from Newtonsoft.Json import *
from Newtonsoft.Json.Linq import *
from Kingdee.BOS.ServiceHelper import *
from Kingdee.BOS.Orm.Metadata.DataEntity import *
from Kingdee.BOS.Orm.DataEntity import *
from Kingdee.BOS.Core.Metadata.EntityElement import *
from Kingdee.BOS.Core.Metadata import *
from Kingdee.BOS.Core.DynamicForm.PlugIn.Args import *
from Kingdee.BOS.Core.Bill.PlugIn.Args import *
from Kingdee.BOS.Core.Bill.PlugIn import *

def DataChanged(e):
    #raise Exception("1")
    #FRECTOTALAMOUNTFOR
    if e.Field.Key.ToUpper() == ("FCONTACTUNIT"):
        #raise Exception(JsonConvert.SerializeObject(this.View.Model.GetValue("FCONTACTUNIT")))
        _Cust=this.View.Model.GetValue("FCONTACTUNIT")
        _CustID = _Cust["Id"]
        #取应付金额
        global gl_yfje
        sSql = "/*dialect*/select sum(FALLAMOUNTFOR) as FALLAMOUNTFOR from (" \
               " select sum(t1.FALLAMOUNTFOR) as FALLAMOUNTFOR" \
               " from T_AP_PAYABLEENTRY t1 left join T_AP_PAYABLE t2" \
               " on t1.FID=t2.FID" \
               " where t2.FSUPPLIERID={0}" \
               " union all" \
               " select sum(t1.FTOTALAMOUNTFOR) as FTOTALAMOUNTFOR from T_AP_OTHERPAYABLEENTRY t1" \
               " left join T_AP_OTHERPAYABLE t2" \
               " on t1.FID=t2.FID" \
               " where t2.FCONTACTUNIT={0}" \
               ") _t".format(_CustID)
        #raise Exception(sSql)
        dbedo = DBServiceHelper.ExecuteDynamicObject(this.Context, sSql)
        if (dbedo.Count > 0):
            gl_yfje = dbedo[0]["FALLAMOUNTFOR"]
        #取付款金额
        global gl_fkje
        sSql = "/*dialect*/select sum(FREALPAYAMOUNTFOR) as FREALPAYAMOUNTFOR from T_AP_PAYBILL" \
               " where FCONTACTUNIT={0}" \
               " and FDOCUMENTSTATUS='C'".format(_CustID)
        dbedo = DBServiceHelper.ExecuteDynamicObject(this.Context, sSql)
        if (dbedo.Count > 0):
            gl_fkje = dbedo[0]["FREALPAYAMOUNTFOR"]
            #this.View.Model.SetValue("FBillNo", _srcBillNo + _billno.zfill(5))
        #raise Exception(str(gl_yfje)+str(gl_fkje))
        global gl_fktkje
        sSql = "/*dialect*/select sum(FREALREFUNDAMOUNTFOR) as FREALREFUNDAMOUNTFOR from T_AP_REFUNDBILL" \
               " where FCONTACTUNIT={0}".format(_CustID)
        dbedo = DBServiceHelper.ExecuteDynamicObject(this.Context, sSql)
        if (dbedo.Count > 0):
            gl_fktkje = dbedo[0]["FREALREFUNDAMOUNTFOR"]
        this.View.Model.SetValue("FPAYAMOUNTHZ", gl_yfje-gl_fkje+gl_fktkje)