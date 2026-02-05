using System;
using System.Collections.Generic;
using System.Linq;
using SqlSugar;
namespace WebFirst.Entities
{
    /// <summary>
    /// 用户
    ///</summary>
    [SugarTable("t_User",TableDescription = "用户")]
    public class User
    {
        /// <summary>
        /// 1 
        ///</summary>
         [SugarColumn(ColumnName="FID",ColumnDescription="1" ,IsPrimaryKey = true ,IsIdentity = true  )]
         public int FID { get; set; }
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
        /// 编码 
        ///</summary>
         [SugarColumn(ColumnName="FCode",ColumnDescription="编码"    )]
         public string Code { get; set; }
        /// <summary>
        /// 名称 
        ///</summary>
         [SugarColumn(ColumnName="FName",ColumnDescription="名称"    )]
         public string Name { get; set; }
        /// <summary>
        /// 密码 
        ///</summary>
         [SugarColumn(ColumnName="FPWD",ColumnDescription="密码"    )]
         public string PWD { get; set; }
    }
}
