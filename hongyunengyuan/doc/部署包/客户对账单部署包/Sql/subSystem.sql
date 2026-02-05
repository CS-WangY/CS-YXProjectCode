IF NOT EXISTS (SELECT 1 FROM t_meta_subsystem WHERE fid='21')
BEGIN
/****** Object:Data       Script Date: 2022-09-01 17:44:40 ******/
DELETE t_meta_subsystem WHERE fid='21' 
INSERT INTO t_meta_subsystem(FID,FTOPCLASSID,FNUMBER,FSEQ,FVISIBLE,FISDEFAULT,FCHECKBOX,FMAPSCCMETAFOLDER,FFUNCPERMISSIONCTRL,FFIELDPERMISSIONCTRL,FSHOWFORMID) VALUES ('21','20',N'CCGL',30,-1,1,0,N'$/K3Cloud V1.0/DataBase/Upgrade/MetaData/4SCM/STK','1','1',null)  

/****** Object:Data       Script Date: 2022-09-01 17:44:40 ******/
DELETE t_meta_subsystem_L WHERE fid='21' 
INSERT INTO t_meta_subsystem_L(FPKID,FID,FLOCALEID,FNAME,FDESCRIPTION) VALUES ('aec45c8e-aaad-4fc4-b1a0-f4e85acb3156','21',2052,N'库存管理',N' ')  

END;
