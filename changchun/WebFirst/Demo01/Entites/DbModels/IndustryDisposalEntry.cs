using System;
using System.Collections.Generic;
using System.Linq;
using SqlSugar;
namespace WebFirst.Entities
{
    /// <summary>
    /// 同行业处置单分录
    ///</summary>
    [SugarTable("t_IndustryDisposalEntry",TableDescription = "同行业处置单分录")]
    public class IndustryDisposalEntry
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
        /// 处置单位 
        ///</summary>
         [SugarColumn(ColumnName="FDisposalName",ColumnDescription="处置单位"    )]
         public string FDisposalName { get; set; }
        /// <summary>
        /// 车牌号 
        ///</summary>
         [SugarColumn(ColumnName="FCarPlate",ColumnDescription="车牌号"    )]
         public string FCarPlate { get; set; }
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
        /// 移出单位 
        ///</summary>
         [SugarColumn(ColumnName="FMoveName",ColumnDescription="移出单位"    )]
         public string FMoveName { get; set; }
        /// <summary>
        /// 移出单位区域 
        ///</summary>
         [SugarColumn(ColumnName="FMoveAddress",ColumnDescription="移出单位区域"    )]
         public string FMoveAddress { get; set; }
    }
}
