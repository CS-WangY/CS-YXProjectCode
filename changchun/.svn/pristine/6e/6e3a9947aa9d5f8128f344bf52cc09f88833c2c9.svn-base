using System;
using System.Collections.Generic;
using System.Linq;
using SqlSugar;
namespace WebFirst.Entities
{
    /// <summary>
    /// 出入库
    ///</summary>
    [SugarTable("t_IOStock",TableDescription = "出入库")]
    public class IOStock
    {
        /// <summary>
        /// 主键 
        ///</summary>
         [SugarColumn(ColumnName="FID",ColumnDescription="主键" ,IsPrimaryKey = true ,IsIdentity = true  )]
         public int FID { get; set; }
        /// <summary>
        /// 单据编号 
        ///</summary>
         [SugarColumn(ColumnName="FBillNo",ColumnDescription="单据编号"    )]
         public string FBillNo { get; set; }
        /// <summary>
        /// 日期 
        ///</summary>
         [SugarColumn(ColumnName="FDate",ColumnDescription="日期"    )]
         public DateTime? FDate { get; set; }
        /// <summary>
        /// 创建人 
        ///</summary>
         [SugarColumn(ColumnName="FCreatorId",ColumnDescription="创建人"    )]
         public int? FCreatorId { get; set; }
        /// <summary>
        /// 创建日期 
        ///</summary>
         [SugarColumn(ColumnName="FCreateDate",ColumnDescription="创建日期"    )]
         public DateTime? FCreateDate { get; set; }
        /// <summary>
        /// 修改人 
        ///</summary>
         [SugarColumn(ColumnName="FModifierId",ColumnDescription="修改人"    )]
         public int? FModifierId { get; set; }
        /// <summary>
        /// 修改日期 
        ///</summary>
         [SugarColumn(ColumnName="FModifyDate",ColumnDescription="修改日期"    )]
         public DateTime? FModifyDate { get; set; }
        /// <summary>
        ///  
        ///</summary>
         [SugarColumn(ColumnName="FType",ColumnDescription=""    )]
         public int? FType { get; set; }
    }
}
