using System;

namespace WebFirst.Api.Models
{
    public class ExtensionClass
    {
    }
    [AttributeUsage(AttributeTargets.Class | AttributeTargets.Method, AllowMultiple = false, Inherited = false)]
    public class NoWrapperAttribute : Attribute
    {
    }
}
