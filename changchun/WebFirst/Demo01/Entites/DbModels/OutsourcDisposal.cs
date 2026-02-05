using System;
using System.Collections.Generic;
using System.Linq;
using SqlSugar;
namespace WebFirst.Entities
{
    /// <summary>
    /// 外委处置
    ///</summary>
    [SugarTable("t_OutsourcDisposal",TableDescription = "外委处置")]
    public class OutsourcDisposal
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
        /// 车牌号 
        ///</summary>
         [SugarColumn(ColumnName="FCarPlate",ColumnDescription="车牌号"    )]
         public string FCarPlate { get; set; }
        /// <summary>
        /// 司机 
        ///</summary>
         [SugarColumn(ColumnName="FCarUser",ColumnDescription="司机"    )]
         public string FCarUser { get; set; }
        /// <summary>
        /// 押运员 
        ///</summary>
         [SugarColumn(ColumnName="FEscort",ColumnDescription="押运员"    )]
         public string FEscort { get; set; }
        /// <summary>
        /// 单据类型 
        ///</summary>
         [SugarColumn(ColumnName="FType",ColumnDescription="单据类型"    )]
         public int? FType { get; set; }
    }
}
