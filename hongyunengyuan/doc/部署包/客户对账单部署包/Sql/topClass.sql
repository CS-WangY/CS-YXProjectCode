IF NOT EXISTS (SELECT 1 FROM t_meta_topclass WHERE FTOPCLASSID='20')
BEGIN
/****** Object:Data       Script Date: 2022-09-01 17:44:40 ******/
DELETE t_meta_topclass WHERE FTOPCLASSID='20' 
INSERT INTO t_meta_topclass(FTOPCLASSID,FSEQ,FVISIBLE,FISDEFAULT,FICON) VALUES ('20',30,-1,1,'SupplyChain')  

/****** Object:Data       Script Date: 2022-09-01 17:44:40 ******/
DELETE t_meta_topclass_L WHERE FTOPCLASSID='20' 
INSERT INTO t_meta_topclass_L(FPKID,FTOPCLASSID,FLOCALEID,FNAME,FTOOLTIPS) VALUES ('a2ac9967-f957-4255-9471-f803ef6ca6b5','20',2052,N'供应链',N' ')  

END;
