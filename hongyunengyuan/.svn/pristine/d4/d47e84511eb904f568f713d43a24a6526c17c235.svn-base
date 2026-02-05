select tb.FCUSTID,tc.FNAME as CNAME
,tb.FDATE,tb.FBILLNO
,t2.FDATAVALUE as scx
,tm.FNUMBER,tml.FNAME as MNAME
,t3.FDATAVALUE as cpdj
,tml.FSPECIFICATION as cpgg
,t4.FDATAVALUE as cphd
,t5.FDATAVALUE as cpys
,tso.FREALQTY
,case when tm.F_WJJT_TEXT1*tso.FREALQTY=NULL or tm.F_WJJT_TEXT1*tso.FREALQTY=0
then 0
else tsorf.FALLAMOUNT/(tm.F_WJJT_TEXT1*tso.FREALQTY)
end as zxdj--重箱单价
,ISNULL(tm.F_WJJT_TEXT1,0)*ISNULL(tso.FREALQTY,0) as zzx--总重箱
,tsorf.FALLAMOUNT--价税合计
,t1.F_WJJT_INTEGER as ppsl--破片数量
,t1.F_WJJT_INTEGER*tm.F_WJJT_DECIMAL as ppzx--单片总重箱
,t1.F_HYNY_AMOUNT--破片金额
,(ISNULL(tm.F_WJJT_TEXT1,0)*ISNULL(tso.FREALQTY,0))-(t1.F_WJJT_INTEGER*tm.F_WJJT_DECIMAL) as jsje
,tb.FSALERID
,sale.FNAME as salename--销售员
,tb.F_LDWJ_FWDZ as 发货地址--地址
,cktb.F_LDWJ_CH as wlch--车号
,wlgs.FNAME as wlgsname--物流公司
,wlgsid.FPHONENUMBER as wlgsphone--联系电话
,tm.F_WJJT_QTY as wlc--长
,tm.F_WJJT_QTY1 as wlk--宽
,tm.F_WJJT_TEXT2 as wlps--片数
from T_SAL_ORDERENTRY t1
left join T_SAL_ORDER tb on t1.FID=tb.FID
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
left join V_BD_SALESMAN_L sale on tb.FSALERID=sale.FID
left join T_SAL_ORDERTRACE wlgsid on t1.FENTRYID=wlgsid.FENTRYID
left join T_BD_KD100LOGISTICSCOM wlgs on wlgsid.FID=wlgs.FID