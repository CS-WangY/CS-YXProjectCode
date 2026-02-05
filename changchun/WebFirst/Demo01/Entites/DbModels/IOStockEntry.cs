using System;
using System.Collections.Generic;
using System.Linq;
using SqlSugar;
namespace WebFirst.Entities
{
    /// <summary>
    /// 出入库分录
    ///</summary>
    [SugarTable("t_IOStockEntry",TableDescription = "出入库分录")]
    public class IOStockEntry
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
        /// 序号 
        ///</summary>
         [SugarColumn(ColumnName="FSEQ",ColumnDescription="序号"    )]
         public int? FSEQ { get; set; }
        /// <summary>
        /// 类别 
        ///</summary>
         [SugarColumn(ColumnName="FType",ColumnDescription="类别"    )]
         public string FType { get; set; }
        /// <summary>
        /// 废物代码 
        ///</summary>
         [SugarColumn(ColumnName="FWLDM",ColumnDescription="废物代码"    )]
         public int? FWLDM { get; set; }
        /// <summary>
        /// 重量（kg） 
        ///</summary>
         [SugarColumn(ColumnName="FZL",ColumnDescription="重量（kg）"    )]
         public decimal? FZL { get; set; }
    }
}
