select *
from (select th.FSTOCKORGID
           , t1.FMATERIALID
           , t2.FNUMBER
           , t2m.FNAME                          as MNAME
           , t2.F_HYBL_ASSISTANT1
           , t3.FDATAVALUE                      as SCX
           , t1.FSHIFTGROUPID
           , t4.FNAME                           as GROUPNAME
           , t2.F_HYBL_ASSISTANT3
           , t5.FDATAVALUE                      as HD
           , t2.F_HYBL_ASSISTANT34
           , t6.FDATAVALUE+'*'+cast(cast(t2.F_WJJT_TEXT2 as decimal(18,0)) as varchar)                      as GG
           , t2.F_HYBL_ASSISTANT33
           , t7.FDATAVALUE                      as DJ
           , sum(t1.FREALQTY)                   as FREALQTY
           , t2.F_WJJT_TEXT1
           , sum(t1.FREALQTY * t2.F_WJJT_TEXT1) as ZZX
      from T_SP_INSTOCKENTRY t1
               left join T_SP_INSTOCK th
                         on t1.FID = th.FID
               left join T_BD_MATERIAL t2
                         on t1.FMATERIALID = t2.FMATERIALID
               left join T_BD_MATERIAL_L t2m
                         on t2.FMATERIALID = t2m.FMATERIALID
               left join T_BAS_ASSISTANTDATAENTRY_L t3
                         on t2.F_HYBL_ASSISTANT1 = t3.FENTRYID
               left join T_PRD_SHIFTGROUP_L t4
                         on t1.FSHIFTGROUPID = t4.FID
               left join T_BAS_ASSISTANTDATAENTRY_L t5
                         on t2.F_HYBL_ASSISTANT3 = t5.FENTRYID
               left join T_BAS_ASSISTANTDATAENTRY_L t6
                         on t2.F_HYBL_ASSISTANT34 = t6.FENTRYID
               left join T_BAS_ASSISTANTDATAENTRY_L t7
                         on t2.F_HYBL_ASSISTANT33 = t7.FENTRYID
      where th.FSTOCKORGID = 102132
        and th.FDATE between '#FDate#' and '#FDateto#'
and
('#DOCSTATUS#'='C' and th.FDOCUMENTSTATUS='C')
or
('#DOCSTATUS#'='ALL' and th.FDOCUMENTSTATUS in ('Z','A','B','C','D'))
or
('#DOCSTATUS#'='N' and th.FDOCUMENTSTATUS in ('Z','A','B','D'))
or
('#DOCSTATUS#' is null and th.FDOCUMENTSTATUS in ('Z','A','B','C','D'))
      group by th.FSTOCKORGID, t1.FMATERIALID, t2.FNUMBER, t2m.FNAME
              , t2.F_HYBL_ASSISTANT1, t3.FDATAVALUE
              , t1.FSHIFTGROUPID, t4.FNAME
              , t2.F_HYBL_ASSISTANT3, t5.FDATAVALUE
              , t2.F_HYBL_ASSISTANT34, t6.FDATAVALUE
              , t2.F_HYBL_ASSISTANT33, t7.FDATAVALUE
              , t2.F_WJJT_TEXT1
      , t2.F_WJJT_TEXT2
) _t1
where SCX like '%#SCX#%'
order by FNUMBER,MNAME,GROUPNAME,SCX,HD,GG,DJ,FREALQTY,ZZX