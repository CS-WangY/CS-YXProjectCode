using System;
using System.Collections.Generic;
using System.Linq;
using SqlSugar;
namespace WebFirst.Entities
{
    /// <summary>
    /// 外委处置分录
    ///</summary>
    [SugarTable("t_OutsourcDisposalEntry",TableDescription = "外委处置分录")]
    public class OutsourcDisposalEntry
    {
        /// <summary>
        /// 主键 
        ///</summary>
         [SugarColumn(ColumnName="FEntryID",ColumnDescription="主键" ,IsPrimaryKey = true ,IsIdentity = true  )]
         public int FEntryID { get; set; }
        /// <summary>
        /// 外键 
        ///</summary>
         [SugarColumn(ColumnName="FID",ColumnDescription="外键"    )]
         public int? FID { get; set; }
        /// <summary>
        /// 联单发起日期 
        ///</summary>
         [SugarColumn(ColumnName="FSDate",ColumnDescription="联单发起日期"    )]
         public DateTime? FSDate { get; set; }
        /// <summary>
        /// 序号 
        ///</summary>
         [SugarColumn(ColumnName="FSEQ",ColumnDescription="序号"    )]
         public int? FSEQ { get; set; }
        /// <summary>
        /// 纸质联单编号 
        ///</summary>
         [SugarColumn(ColumnName="FBillNo",ColumnDescription="纸质联单编号"    )]
         public string FBillNo { get; set; }
        /// <summary>
        /// 移出人名称 
        ///</summary>
         [SugarColumn(ColumnName="FUserName",ColumnDescription="移出人名称"    )]
         public string FUserName { get; set; }
        /// <summary>
        /// 移出人所在县（市）区 
        ///</summary>
         [SugarColumn(ColumnName="FAddress",ColumnDescription="移出人所在县（市）区"    )]
         public string FAddress { get; set; }
        /// <summary>
        /// 移出人类别 
        ///</summary>
         [SugarColumn(ColumnName="FMoveType",ColumnDescription="移出人类别"    )]
         public string FMoveType { get; set; }
        /// <summary>
        /// 废物名称 
        ///</summary>
         [SugarColumn(ColumnName="FScrapsName",ColumnDescription="废物名称"    )]
         public string FScrapsName { get; set; }
        /// <summary>
        /// 废物代码 
        ///</summary>
         [SugarColumn(ColumnName="FScrapsCode",ColumnDescription="废物代码"    )]
         public string FScrapsCode { get; set; }
        /// <summary>
        /// 联单填写重量（吨） 
        ///</summary>
         [SugarColumn(ColumnName="FZL",ColumnDescription="联单填写重量（吨）"    )]
         public decimal? FZL { get; set; }
        /// <summary>
        /// 承运方名称 
        ///</summary>
         [SugarColumn(ColumnName="FCYFNAME",ColumnDescription="承运方名称"    )]
         public string FCYFNAME { get; set; }
        /// <summary>
        /// 处置方名称 
        ///</summary>
         [SugarColumn(ColumnName="FCZFNAME",ColumnDescription="处置方名称"    )]
         public string FCZFNAME { get; set; }
        /// <summary>
        /// 处置单位入场时间 
        ///</summary>
         [SugarColumn(ColumnName="FCZDWDATE",ColumnDescription="处置单位入场时间"    )]
         public DateTime? FCZDWDATE { get; set; }
        /// <summary>
        /// 承运车辆车牌号 
        ///</summary>
         [SugarColumn(ColumnName="FCYCLCPH",ColumnDescription="承运车辆车牌号"    )]
         public string FCYCLCPH { get; set; }
        /// <summary>
        /// 处置单位入场复秤重量（吨） 
        ///</summary>
         [SugarColumn(ColumnName="FRCZL",ColumnDescription="处置单位入场复秤重量（吨）"    )]
         public decimal? FRCZL { get; set; }
    }
}
