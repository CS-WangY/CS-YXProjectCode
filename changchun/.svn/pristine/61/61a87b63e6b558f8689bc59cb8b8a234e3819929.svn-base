using System.Collections.Generic;

namespace WebFirst.Api.Models
{
    /// <summary>
    /// API返回数据规范实体方法
    /// </summary>
    public class ApiResult
    {
        static protected Dictionary<string, object> result(object resultcode = null, object resultmsg = null, object resutldata = null)
        {
            Dictionary<string, object> oDict = new Dictionary<string, object>();

            oDict.Add("rflag", resultcode);
            oDict.Add("msg", resultmsg);
            if (resutldata == null)
            {
                oDict.Add("resdata", "");
            }
            else
            {
                oDict.Add("resdata", resutldata);
            }

            return oDict;
        }

        /// <summary>
        /// 正常信息
        /// </summary>
        /// <param name="resutldata"></param>
        /// <returns></returns>
        static public Dictionary<string, object> Success(Result resutl = null)
        {
            return result(resutl.resultcode, resutl.resultmsg, resutl.resutldata);
        }
        /// <summary>
        /// 错误信息
        /// </summary>
        /// <param name="resultmsg"></param>
        /// <param name="resutldata"></param>
        /// <returns></returns>
        static public Dictionary<string, object> Error(Result resutl = null)
        {
            return result("ERROR", resutl.resultmsg, resutl.resutldata);
        }
        /// <summary>
        /// 
        /// </summary>
        /// <param name="resultmsg"></param>
        /// <param name="resutldata"></param>
        /// <returns></returns>
        static public Dictionary<string, object> Error(string resultmsg = "", object resutldata = null)
        {
            return result("ERROR", resultmsg, resutldata);
        }
    }
    public class Result
    {
        public string resultcode { get; set; }
        public string resultmsg { get; set; }
        public object resutldata { get; set; }
    }
    public class MenuList
    {
        public int index { get; set; }
        public string name { get; set; }
    }
}
