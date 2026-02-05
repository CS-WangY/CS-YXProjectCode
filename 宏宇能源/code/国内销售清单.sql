select * from (
select tb.FCUSTID,tc.FNAME as CNAME
,tb.FDATE,tb.FBILLNO
,t2.FDATAVALUE as scx
,tm.FNUMBER,tml.FNAME as MNAME
,t3.FDATAVALUE as cpdj
,tml.FSPECIFICATION as cpgg
,t4.FDATAVALUE as Fcphd
,t5.FDATAVALUE as cpys
,t1.FQTY
--,case when tm.F_WJJT_TEXT1*t1.FQTY=NULL or tm.F_WJJT_TEXT1*t1.FQTY=0
--then 0
--else tsorf.FALLAMOUNT/(tm.F_WJJT_TEXT1*t1.FQTY)
--end as zxdj--重箱单价
,tsorf.FTAXPRICE as zxdj
,ISNULL(tm.F_WJJT_TEXT1,0)*ISNULL(t1.FQTY,0) as zzx--总重箱
--,tsorf.FALLAMOUNT--价税合计
-- ,Round((ISNULL(tm.F_WJJT_TEXT1,0)*ISNULL(t1.FQTY,0))*tsorf.FTAXPRICE,2) as FALLAMOUNT--价税合计
,Round(tsorf.FALLAMOUNT,2) as FALLAMOUNT --价税合计
,t1.F_WJJT_INTEGER as ppsl--破片数量
,t1.F_WJJT_INTEGER*tm.F_WJJT_DECIMAL as ppzx--单片总重箱
-- ,t1.F_HYNY_AMOUNT--破片金额
,t1.F_WJJT_INTEGER*tsorf.FTAXPRICE as F_HYNY_AMOUNT
,(ISNULL(tm.F_WJJT_TEXT1,0)*ISNULL(t1.FQTY,0))-(t1.F_WJJT_INTEGER*tm.F_WJJT_DECIMAL) as jszzx--结算总重箱
,tsorf.FALLAMOUNT-(t1.F_WJJT_INTEGER*tsorf.FTAXPRICE) as jsje--结算金额
,tb.FSALERID
,sale.FNAME as salename--销售员
,tb.F_WJJT_TEXT2 as 发货地址--地址
,tb.F_WJJT_TEXT1 as wlch--车号
,tb.F_WJJT_COMBO as wlgsname--物流公司
,tb.F_WJJT_TEXT as wlgsphone--联系电话
,tm.F_WJJT_QTY/1000 as wlc--长
,tm.F_WJJT_QTY1/1000 as wlk--宽
,tm.F_WJJT_TEXT2 as wlps--片数
from T_SAL_ORDERENTRY t1
left join T_SAL_ORDER tb on t1.FID=tb.FID
left join T_BD_CUSTOMER tcn on tb.FCUSTID=tcn.FCUSTID
left join T_BD_CUSTOMER_L tc on tb.FCUSTID=tc.FCUSTID
left join T_BD_MATERIAL tm on t1.FMATERIALID=tm.FMATERIALID
left join T_BD_MATERIAL_L tml on tm.FMATERIALID=tml.FMATERIALID
left join T_BAS_ASSISTANTDATAENTRY_L t2 on tm.F_HYBL_ASSISTANT1=t2.FENTRYID
left join T_BAS_ASSISTANTDATAENTRY_L t3 on tm.F_HYBL_ASSISTANT33=t3.FENTRYID
left join T_BAS_ASSISTANTDATAENTRY_L t4 on tm.F_HYBL_ASSISTANT3=t4.FENTRYID
left join T_BAS_ASSISTANTDATAENTRY_L t5 on tm.F_HYBL_ASSISTANT31=t5.FENTRYID
left join T_SAL_ORDERENTRY_F tsorf on t1.FENTRYID=tsorf.FENTRYID
left join T_SAL_OUTSTOCKENTRY tso on t1.FENTRYID=tso.FENTRYID
left join T_SAL_OUTSTOCK cktb on tso.FID=cktb.FID
left join V_BD_SALESMAN_L sale on cktb.FSALESMANID=sale.FID

where tb.FDOCUMENTSTATUS='C'
and tb.FSALEORGID=102132
and tm.FMATERIALGROUP=102852
and tb.FDATE between '#FDate#' and '#FDateto#'
and tml.FNAME like '%#FMaterialName#%'
and tcn.FNUMBER like '%#CUSTID#%'
and t4.FDATAVALUE like '%#CPHD#%'
and t3.FDATAVALUE like '%#CPDJ#%'
and tb.F_WJJT_TEXT1 like '%#CPH#%'
and tb.FBILLNO like '%#FBillNO#%'

) _t
order by FDATE,CNAME
