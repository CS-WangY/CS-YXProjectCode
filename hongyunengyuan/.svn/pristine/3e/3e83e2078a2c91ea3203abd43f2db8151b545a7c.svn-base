# -*- coding: utf-8 -*-
import clr

# 添加对cloud插件开发的常用组件的引用
clr.AddReference('System')
clr.AddReference('System.Data')
clr.AddReference('Kingdee.BOS')
clr.AddReference('Kingdee.BOS.Model')
clr.AddReference('Kingdee.BOS.Core')
clr.AddReference('Kingdee.BOS.App')
clr.AddReference('Kingdee.BOS.ServiceHelper')
clr.AddReference('Newtonsoft.Json')
# 导入cloud基础库中的常用实体对象（分命名空间导入，不会递归导入）
from Kingdee.BOS import *
from Kingdee.BOS.Core import *
from Kingdee.BOS.Core.DependencyRules import *
from Kingdee.BOS.Core.Bill import *
from Kingdee.BOS.Core.DynamicForm.PlugIn import *
from Kingdee.BOS.Core.DynamicForm.PlugIn.ControlModel import *
from Kingdee.BOS.Core.Metadata import *
from System import *
from System.Data import *
from Kingdee.BOS.App.Data import *
from System.Collections.Generic import List
from Kingdee.BOS.ServiceHelper import *
from Kingdee.BOS.Model.Report import *
from Kingdee.BOS.Core.Report.PlugIn import *
from Kingdee.BOS.Core.Report import *
from Newtonsoft.Json import JsonConvert
from Newtonsoft.Json.Linq import *
from Kingdee.BOS.JSON import *


# 报表页面数据加载完毕
def AfterBindData(e):
    reportModel = this.Model
    customFilterObj = reportModel.FilterParameter.CustomFilter
    _orgid = customFilterObj["FOrgId"]
    _custid = customFilterObj["FCUSTID"]
    _custtoid = customFilterObj["FCUSTIDTO"]
    this.Model.SetItemValueByID("FOrgId", reportModel.FilterParameter.CustomFilter["FOrgId_Id"], 0)
    this.Model.SetValue("F_HYNY_Text", str(_orgid["Name"]))
    this.Model.SetValue("FDateH", reportModel.FilterParameter.CustomFilter["FDate"], 0)
    this.Model.SetValue("FDateTo", reportModel.FilterParameter.CustomFilter["FDateTo"], 0)
    this.Model.SetItemValueByID("FCUSTIDH", reportModel.FilterParameter.CustomFilter["FCUSTID_Id"], 0)
    this.Model.SetItemValueByID("FCUSTIDTO", reportModel.FilterParameter.CustomFilter["FCUSTIDTO_Id"], 0)
    this.Model.SetValue("F_HYNY_Text1", str(_custid["Name"]))
    this.Model.SetValue("F_HYNY_Text11", str(_custtoid["Name"]))

    this.View.UpdateView("FOrgId")
    this.View.UpdateView("FDateH")
    this.View.UpdateView("FDateTo")
    this.View.UpdateView("FCUSTIDH")
    this.View.UpdateView("FCUSTIDTO")
    this.View.UpdateView("F_HYNY_Text")
    this.View.UpdateView("F_HYNY_Text1")
    this.View.UpdateView("F_HYNY_Text11")