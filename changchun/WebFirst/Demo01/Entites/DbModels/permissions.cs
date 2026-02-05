using System;
using System.Collections.Generic;
using System.Linq;
using SqlSugar;
namespace WebFirst.Entities
{
    /// <summary>
    /// 权限表
    ///</summary>
    [SugarTable("t_permissions",TableDescription = "权限表")]
    public class permissions
    {
        /// <summary>
        /// 主键 
        ///</summary>
         [SugarColumn(ColumnName="FID",ColumnDescription="主键" ,IsPrimaryKey = true ,IsIdentity = true  )]
         public int FID { get; set; }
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
    }
}
