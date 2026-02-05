using System;
using System.Collections.Generic;
using System.Linq;
using SqlSugar;
namespace WebFirst.Entities
{
    /// <summary>
    /// 收集分录
    ///</summary>
    [SugarTable("t_CollectEntry",TableDescription = "收集分录")]
    public class CollectEntry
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
        ///  
        ///</summary>
         [SugarColumn(ColumnName="FSEQ",ColumnDescription=""    )]
         public int? FSEQ { get; set; }
        /// <summary>
        /// 医疗机构 
        ///</summary>
         [SugarColumn(ColumnName="FMedicalOrgID",ColumnDescription="医疗机构"    )]
         public int? FMedicalOrgID { get; set; }
        /// <summary>
        /// 感染性 
        ///</summary>
         [SugarColumn(ColumnName="Fgrxkg",ColumnDescription="感染性"    )]
         public decimal? Fgrxkg { get; set; }
        /// <summary>
        /// 损伤性 
        ///</summary>
         [SugarColumn(ColumnName="Fsxxkg",ColumnDescription="损伤性"    )]
         public decimal? Fsxxkg { get; set; }
        /// <summary>
        /// 病理性 
        ///</summary>
         [SugarColumn(ColumnName="Fblxkg",ColumnDescription="病理性"    )]
         public decimal? Fblxkg { get; set; }
        /// <summary>
        /// 药物性 
        ///</summary>
         [SugarColumn(ColumnName="Fywxkg",ColumnDescription="药物性"    )]
         public decimal? Fywxkg { get; set; }
        /// <summary>
        /// 化学性 
        ///</summary>
         [SugarColumn(ColumnName="Fhxxkg",ColumnDescription="化学性"    )]
         public decimal? Fhxxkg { get; set; }
        /// <summary>
        /// 登记卡重量 
        ///</summary>
         [SugarColumn(ColumnName="Fdjkzl",ColumnDescription="登记卡重量"    )]
         public decimal? Fdjkzl { get; set; }
        /// <summary>
        /// 磅单重量 
        ///</summary>
         [SugarColumn(ColumnName="Fbdzl",ColumnDescription="磅单重量"    )]
         public decimal? Fbdzl { get; set; }
        /// <summary>
        /// 收集家数 
        ///</summary>
         [SugarColumn(ColumnName="Fsjjs",ColumnDescription="收集家数"    )]
         public int? Fsjjs { get; set; }
        /// <summary>
        /// 车次 
        ///</summary>
         [SugarColumn(ColumnName="Fcc",ColumnDescription="车次"    )]
         public int? Fcc { get; set; }
    }
}
