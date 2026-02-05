with
table1 as (
select FCUSTID,CNAME
,sum(FQTY) as FQTY
,Round(sum(F_WJJT_TEXT1),2) as F_WJJT_TEXT1
,Round(sum(ckzx),2) as ckzx
,Round(sum(F_WJJT_INTEGER),2) as F_WJJT_INTEGER
,Round(sum(F_WJJT_DECIMAL),2) as F_WJJT_DECIMAL
,Round(sum(jszx),2) as jszx
,Round(sum(FTAXPRICE),2) as FTAXPRICE
,Round(sum(jsje),2) as jsje
,Round(sum(psje),2) as psje
,Round(sum(psl),2) as psl
,Round(sum(FALLAMOUNT),2) as FALLAMOUNT
from (
select
tb.FCUSTID
,tcl.FNAME as CNAME
,t1.FMATERIALID
,tm.FNUMBER as MNUMBER
,tml.FNAME as MNAME
,t1.FQTY--销售数量
,tm.F_WJJT_TEXT1--物料单位重箱
,t1.FQTY*tm.F_WJJT_TEXT1 as ckzx--出库重箱
,t1.F_WJJT_INTEGER--破片数量
,tm.F_WJJT_DECIMAL--单片重箱
,(t1.FQTY*tm.F_WJJT_TEXT1)-(t1.F_WJJT_INTEGER*tm.F_WJJT_DECIMAL) as jszx--结算重箱
,t1f.FTAXPRICE--含税单价
,t1f.FALLAMOUNT-(t1.F_WJJT_INTEGER*t1f.FTAXPRICE) as jsje--结算金额
,t1.F_WJJT_INTEGER*t1f.FTAXPRICE as psje--破损金额
,case
when t1f.FALLAMOUNT-(t1.F_WJJT_INTEGER*t1f.FTAXPRICE) = NULL
or t1f.FALLAMOUNT-(t1.F_WJJT_INTEGER*t1f.FTAXPRICE) = 0
then 0 else
(t1.F_WJJT_INTEGER*t1f.FTAXPRICE)/(t1f.FALLAMOUNT-(t1.F_WJJT_INTEGER*t1f.FTAXPRICE))
end as psl--破损率
,t1f.FALLAMOUNT
from T_SAL_ORDERENTRY t1
left join T_BD_MATERIAL tm on t1.FMATERIALID=tm.FMATERIALID
left join T_BD_MATERIAL_L tml on tml.FMATERIALID=tm.FMATERIALID
left join T_SAL_ORDERENTRY_F t1f on t1.FENTRYID=t1f.FENTRYID
left join T_SAL_ORDER tb on t1.FID=tb.FID
left join T_BD_CUSTOMER tc on tb.FCUSTID=tc.FCUSTID
left join T_BD_CUSTOMER_L tcl on tc.FCUSTID=tcl.FCUSTID
where DATEPART(month,tb.FDATE)=DATEPART(month,'#FDate#')
and tc.FPRIMARYGROUP=194293
) _t1
group by FCUSTID,CNAME
)
,table2 as
(
select FCONTACTUNIT,FNAME
,sum(khfl) as khfl--返利
,sum(khdk) as khdk--调款
,sum(cdhk) as cdhk--承兑汇款
,sum(xjhk) as xjhk--现金汇款
,sum(FREALRECAMOUNTFOR) as FREALRECAMOUNTFOR--总额
,sum(cdhk)/sum(FREALRECAMOUNTFOR) as cdbl--承兑比例
,sum(xjhk)/sum(FREALRECAMOUNTFOR) as xjbl--现金比例
from (
select tb.FCONTACTUNIT,tcl.FNAME
,ISNULL(case when tmfl.FCAPTION='返利' then t1.FREALRECAMOUNTFOR end,0) as khfl
,ISNULL(case when tmfl.FCAPTION='调款' then t1.FREALRECAMOUNTFOR end,0) as khdk
,ISNULL(case when stl.FNAME<>'现金' then t1.FREALRECAMOUNTFOR end,0) as cdhk
,ISNULL(case when stl.FNAME='现金' then t1.FREALRECAMOUNTFOR end,0) as xjhk
,t1.FREALRECAMOUNTFOR--总额
from T_AR_RECEIVEBILLENTRY t1
left join T_AR_RECEIVEBILL tb on t1.FID=tb.FID
left join T_BD_CUSTOMER_L tcl on tb.FCONTACTUNIT=tcl.FCUSTID
--left join T_CN_RECPAYPURPOSE_L recp on t1.FPURPOSEID=recp.FID

left join T_META_FORMENUMITEM tmf on tb.F_HYNY_LX=tmf.FVALUE
and tmf.FID='672047db-f375-41f2-8bb0-f7d2bc61d118'
left join T_META_FORMENUMITEM_L tmfl on tmf.FENUMID=tmfl.FENUMID

left join T_BD_SETTLETYPE_L stl on t1.FSETTLETYPEID=stl.FID
where DATEPART(month,tb.FDATE)=DATEPART(month,'#FDate#')
) _t1
group by FCONTACTUNIT,FNAME
)
,table3 as
(
select
tb.FCUSTID,tcl.FNAME
,sum(ISNULL(case when t4.FDATAVALUE='一线' then t1.FQTY*tm.F_WJJT_TEXT1 end,0)) as WLXL1
,sum(t1f.FALLAMOUNT) as FALLAMOUNT1
,sum(ISNULL(case when t4.FDATAVALUE='二线' then t1.FQTY*tm.F_WJJT_TEXT1 end,0)) as WLXL2
,sum(t1f.FALLAMOUNT) as FALLAMOUNT2
from T_SAL_ORDERENTRY t1
left join T_BD_MATERIAL tm on t1.FMATERIALID=tm.FMATERIALID
left join T_BD_MATERIAL_L tml on tml.FMATERIALID=tm.FMATERIALID
left join T_SAL_ORDERENTRY_F t1f on t1.FENTRYID=t1f.FENTRYID
left join T_SAL_ORDER tb on t1.FID=tb.FID
left join T_BAS_ASSISTANTDATAENTRY_L t4 on tm.F_HYBL_ASSISTANT1=t4.FENTRYID
left join T_BD_CUSTOMER_L tcl on tb.FCUSTID=tcl.FCUSTID
where DATEPART(month,tb.FDATE)=DATEPART(month,'#FDate#')
group by tb.FCUSTID,tcl.FNAME
)
select t1.*,t2.*,t3.WLXL1,t3.FALLAMOUNT1,t3.WLXL2,t3.FALLAMOUNT2
,case when t1.jsje is null or t1.jsje=0 then 0
else
t2.FREALRECAMOUNTFOR/t1.jsje end as hkl
from table1 t1 left join table2 t2 on t1.FCUSTID=t2.FCONTACTUNIT
left join table3 t3 on t1.FCUSTID=t3.FCUSTID