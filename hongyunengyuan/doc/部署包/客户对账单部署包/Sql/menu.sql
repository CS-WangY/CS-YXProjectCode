IF NOT EXISTS (SELECT 1 FROM t_meta_topclass WHERE FTOPCLASSID='20')
BEGIN
/****** Object:Data       Script Date: 2022-09-01 17:44:40 ******/
DELETE t_meta_topclass WHERE FTOPCLASSID='20' 
INSERT INTO t_meta_topclass(FTOPCLASSID,FSEQ,FVISIBLE,FISDEFAULT,FICON) VALUES ('20',30,-1,1,'SupplyChain')  

/****** Object:Data       Script Date: 2022-09-01 17:44:40 ******/
DELETE t_meta_topclass_L WHERE FTOPCLASSID='20' 
INSERT INTO t_meta_topclass_L(FPKID,FTOPCLASSID,FLOCALEID,FNAME,FTOOLTIPS) VALUES ('a2ac9967-f957-4255-9471-f803ef6ca6b5','20',2052,N'供应链',N' ')  

END;
IF NOT EXISTS (SELECT 1 FROM t_meta_subsystem WHERE fid='23')
BEGIN
/****** Object:Data       Script Date: 2022-09-01 17:44:40 ******/
DELETE t_meta_subsystem WHERE fid='23' 
INSERT INTO t_meta_subsystem(FID,FTOPCLASSID,FNUMBER,FSEQ,FVISIBLE,FISDEFAULT,FCHECKBOX,FMAPSCCMETAFOLDER,FFUNCPERMISSIONCTRL,FFIELDPERMISSIONCTRL,FSHOWFORMID) VALUES ('23','20',N'XSYFX',20,-1,1,0,N'$/K3Cloud V1.0/DataBase/Upgrade/MetaData/4SCM/SAL','1','1',null)  

/****** Object:Data       Script Date: 2022-09-01 17:44:40 ******/
DELETE t_meta_subsystem_L WHERE fid='23' 
INSERT INTO t_meta_subsystem_L(FPKID,FID,FLOCALEID,FNAME,FDESCRIPTION) VALUES ('16b79e81-d4cf-4a20-95db-d8632650c2d7','23',2052,N'销售管理',N' ')  

END;
IF NOT EXISTS (SELECT 1 FROM t_meta_consolesubfunc WHERE fsubfuncid='f2d5a37f2a0949b29a1ffbba0248abfe')
BEGIN
/****** Object:Data       Script Date: 2022-09-01 17:44:40 ******/
DELETE t_meta_consolesubfunc WHERE fsubfuncid='f2d5a37f2a0949b29a1ffbba0248abfe' 
INSERT INTO t_meta_consolesubfunc(FSUBFUNCID,FNUMBER,FSUBSYSTEMID,FSEQ,FISDEFAULT) VALUES ('f2d5a37f2a0949b29a1ffbba0248abfe',N'BBFX',N'23',50,0)  

/****** Object:Data       Script Date: 2022-09-01 17:44:40 ******/
DELETE t_meta_consolesubfunc_L WHERE fsubfuncid='f2d5a37f2a0949b29a1ffbba0248abfe' 
INSERT INTO t_meta_consolesubfunc_L(FPKID,FSUBFUNCID,FLOCALEID,FNAME,FDESCRIPTION) VALUES ('dab7bc63a0a34d04b99758b86722caa6','f2d5a37f2a0949b29a1ffbba0248abfe',2052,N'报表分析',N' ')  

END;
IF NOT EXISTS (SELECT 1 FROM t_meta_consoledetail WHERE fsubfuncid='f2d5a37f2a0949b29a1ffbba0248abfe' and fobjectid='WJJT_KHDZD' and ftype='0')
BEGIN
INSERT INTO t_meta_consoledetail
                                                 (FDETAILFUNCID,
                                                  FSUBFUNCID,
                                                  FNUMBER,
                                                  FOBJECTID,
                                                  FTYPE,
                                                  FSTATUS,
                                                  FPERMISSIONITEMID,
                                                  FSEQ,
                                                  FPARAM,
                                                  FCUSTOMPARAMS,
                                                  FTHUMB,
                                                  FLEVEL,
                                                  FVISIBLE,
                                                  FFUNCTIONGROUP,
                                                  FAUTHPMOBJECTTYPEID) 
                                               VALUES 
                                                  ('1e012156-0c01-4178-a529-5b153f1e9d05','f2d5a37f2a0949b29a1ffbba0248abfe',N'客户对账单', 'WJJT_KHDZD','0','1' ,' ',0,N'{"FormId":"WJJT_KHDZD","ShowType":"1","formType":"bill"}',N'',null,0,29,13094,' ')
INSERT INTO t_meta_consoledetail_l
                                                       (FPKID,
                                                        FDETAILFUNCID,
                                                        FLOCALEID,
                                                        FNAME) 
                                                      VALUES 
                                                        ('e59ac409-6c4b-4dad-a9fc-b2b97cb8b87d','1e012156-0c01-4178-a529-5b153f1e9d05',2052,N'客户对账单 - 新增')
END;
