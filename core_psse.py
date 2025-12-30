import os
import sys

title_load = 	['HCM','Đồng Nai','HCM', 'Tây Ninh', 'HCM','Đồng Nai', 'Lâm Đồng','Lâm Đồng','Tây Ninh', \
                'Đồng Tháp','Vĩnh Long','Cần Thơ', 'Cần Thơ','Cần Thơ','An Giang','An Giang', 'Vĩnh Long', \
                'Vĩnh Long', 'Đồng Tháp', 'Cà Mau', 'Cà Mau','Lâm Đồng','Lâm Đồng']

range_load = [400, 450, 400, 351, 400, 450, 354, 354, 351, 367, 365, 360, 360, 360, 363, 363, 365, 365, 367, 369, 369, 354, 354]

range_load1 = [4250, 4900, 5150, 5320, 5390, 5510, 5580, 5740, 5800, 5900, 6000, 6070, 6240, 6290, 6360, 6430, 6550, 6620, 6670, 6740, 6790, 6951, 9160]
range_load2 = [4899, 5149, 5319, 5389, 5509, 5579, 5699, 5799, 5899, 5999, 6069, 6239, 6289, 6359, 6429, 6549, 6619, 6669, 6739, 6789, 6899, 7999, 9269]

province_connect = [
    [351, [400, 450, 367]],
    [354, [400, 450, 708]],
    [360, [363, 365, 367, 369]],
    [363, [360, 365, 367, 369, 9000]],
    [365, [360, 367]],
    [367, [351, 360, 363, 365]],
    [369, [360, 363]],
    [400, [351, 354, 367, 450]],
    [450, [351, 354, 400, 712]]
]

# Các nhóm vùng miền được cập nhật lại, chỉ chứa mã các tỉnh sau khi sáp nhập.
nam_trung_bo = [354]
dong_nam_bo = [450, 351, 400]
tay_nam_bo = [367, 365, 363, 360, 369]
tp_hcm = [400]
kv_500 = [50, 500]
kv_a3 = [701,702,703,704,705,706,707,708,709,710,711,712 ]


def sort_data(data,column,direction=0):
    def range(elem):
        return elem[column]
    if direction == 1:
        _direction = True
    elif direction == 0:
        _direction = False
    data.sort(reverse=_direction, key=range)
    return data
try:
    import redirect
    environ = 'pti'
except:
    environ = 'cmd'
    pass

def run_psse():
    global psspy, PSSEVERSION,_i,_f,_s
    try:
        import psspy
        PSSEVERSION = psspy.psseversion()[1]
##  psspy.clearprogressoutput() # Xóa dữ liệu hiển thị ở Progress
    except:
        try:
            try:
                import psse3506
            except:
                import psse3504
            import psspy
            PSSEVERSION = psspy.psseversion()[1]
            psspy.psseinit(50000)
            _i=psspy.getdefaultint()
            _f=psspy.getdefaultreal()
            _s=psspy.getdefaultchar()
            if environ == 'pti':
                redirect.psse2py()
        except ImportError:
            print('warning','Error','Phần mềm không kết nối được với PSSE@35\nhoặc bạn chưa cắm token PSSE, vui lòng thử lại.')


#---------------------------------------------------     Select zone      -----------------------------------------------------
class select_zone:
    def all(self,minkv,maxkv):
        psspy.bsys(0, 1, [minkv, maxkv], 0, [], 0, [], 0, [], 0, [])
    def nam(self,minkv,maxkv):
        psspy.bsys(0,1,[minkv, maxkv],1,[20],0,[],0,[],0,[])
    def bac(self,minkv,maxkv):
        psspy.bsys(0,1,[minkv, maxkv],1,[10],0,[],0,[],0,[])
    def trung(self,minkv,maxkv):
        psspy.bsys(0,1,[minkv, maxkv],1,[30],0,[],0,[],0,[])

    def load(self):
        psspy.bsys(0,1,[0.0, 500.],2,[20,9000],0,[],0,[],24,[350,351,352,353,354,355,356,357,358,359,360,361,362,363,364,365,366,367,368,369,400,450,9000,1700])

#---------------------------------------------------     API PSSE      -----------------------------------------------------
class pss_api:
    def show_pg(self):
        psspy.progress_output(islct=1)
        return
    def hide_pg(self):
        psspy.progress_output(islct=6)
        return
    def clear_pg(self):
        psspy.clearprogressoutput()
        return
    def show_alert(self):
        psspy.alert_output(islct=1)
        return
    def hide_alert(self):
        psspy.alert_output(islct=6)
        return
    def clear_alert(self):
        psspy.clearalertoutput()
        return
    def show_rp(self):
        psspy.report_output(1)
        return
    def hide_rp(self):
        psspy.report_output(6)
        return
    def area(self,bus):  #--------------   BUS   ----------------
        bus=int(bus)
        return str(psspy.busint(bus,string = 'AREA')[1])
    def owner(self,bus):
        bus=int(bus)
        return str(psspy.busint(bus,string = 'OWNER')[1])
    def zone(self,bus):
        bus=int(bus)
        return str(psspy.busint(bus,string = 'ZONE')[1])
    def zone_name(self,bus):
        bus=int(bus)
        return str(psspy.zonnam(int(psspy.busint(bus,string = 'ZONE')[1]))[1])
    def zone_name_vn(self,bus):
        bus=int(bus)
        try:
            index = load_zone.index(int(psspy.busint(bus,string = 'ZONE')[1]))
            return title_load[index]
        except:
            return str(psspy.zonnam(int(psspy.busint(bus,string = 'ZONE')[1]))[1]) 
    def zone_real(self,bus):
        bus=str(bus)
        if len(bus)==6 and int(bus)>=425000 and int(bus)<=800000:
            rng_load =  range_load
            rng_load1 = range_load1
            rng_load2 = range_load2
            station = int(bus[:4])
            for i in range(len(rng_load)):
                if station >= rng_load1[i] and station <= rng_load2[i]:
                    return rng_load[i]
        elif len(bus)== 5:
            return '500'
        elif int(bus) >  950000:
            return '9000'
        else:
            return '30'
    def region(self,bus):
        zone = int(self.zone_real(bus))
        all_zone = [[u'TP HCM',tp_hcm],[u'Nam Trung Bộ',nam_trung_bo],\
                    [u'Đông Nam Bộ',dong_nam_bo],[u'Tây Nam Bộ',tay_nam_bo],[u'500',[500]],[u'A3',[30]],[u'Campuchia',[9000]]]
        for m in all_zone:
            if zone in m[1]:
                return m[0]
    def vol(self,bus):
        bus=int(bus)
        return int(psspy.busdat(int(bus),'BASE')[1])
    def vol_pu(self,bus):
        bus=int(bus)
        return round(float(psspy.busdat(bus ,string='PU')[1]),3)
    def vol_kv(self,bus):
        bus=int(bus)
        return round(float(psspy.busdat(bus ,string='KV')[1]),1)
    def namebus(self,bus):
        bus=int(bus)
        name = psspy.notona(bus)[1]
        if name == None:
            return 'None'
        else:
            return psspy.notona(bus)[1][:12].replace(" ","")
    def r_branch(self,ibus,jbus,ickt):  #--------------   BRANCH   ----------------
        ibus=int(ibus);jbus=int(jbus);ickt=str(ickt)
        return round(psspy.brndt2(ibus,jbus,ickt,string='RX')[1].real,7)
    def r0_branch(self,ibus,jbus,ickt):  #--------------   BRANCH   ----------------
        ibus=int(ibus);jbus=int(jbus);ickt=str(ickt)
        return round(psspy.brndt2(ibus,jbus,ickt,string='RXZ')[1].real,7)
    def x_branch(self,ibus,jbus,ickt):
        ibus=int(ibus);jbus=int(jbus);ickt=str(ickt)
        return round(psspy.brndt2(ibus,jbus,ickt,string='RX')[1].imag,7)
    def x0_branch(self,ibus,jbus,ickt):
        ibus=int(ibus);jbus=int(jbus);ickt=str(ickt)
        return round(psspy.brndt2(ibus,jbus,ickt,string='RXZ')[1].imag,7)
    def b_branch(self,ibus,jbus,ickt):
        ibus=int(ibus);jbus=int(jbus);ickt=str(ickt)
        return round(psspy.brndat(ibus,jbus,ickt,string='CHARG')[1],7)
    def b0_branch(self,ibus,jbus,ickt):
        ibus=int(ibus);jbus=int(jbus);ickt=str(ickt)
        return round(psspy.brndat(ibus,jbus,ickt,string='CHARGZ')[1],7)
    def pcta_branch(self,ibus,jbus,ickt):
        ibus=int(ibus);jbus=int(jbus);ickt=str(ickt)
        return round(float(psspy.brnmsc(ibus,jbus,ickt,string='PCTRTA')[1]),1)
    def sta_branch(self,ibus,jbus,ickt):
        ibus=int(ibus);jbus=int(jbus);ickt=str(ickt)
        return int(psspy.brnint(ibus,jbus,ickt,string='STATUS')[1])
    def p_branch(self,ibus,jbus,ickt):
        ibus=int(ibus);jbus=int(jbus);ickt=str(ickt)
        return round(float(psspy.brnflo(ibus,jbus,ickt)[1].real),1)
    def q_branch(self,ibus,jbus,ickt):
        ibus=int(ibus);jbus=int(jbus);ickt=str(ickt)
        return round(float(psspy.brnflo(ibus,jbus,ickt)[1].imag),1)
    def length_branch(self,ibus,jbus,ickt):
        ibus=int(ibus);jbus=int(jbus);ickt=str(ickt)
        return round(float(psspy.brndat(ibus,jbus,ickt,string='LENGTH')[1]),2)
    def sbase_branch(self,ibus,jbus,ickt):
        ibus=int(ibus);jbus=int(jbus);ickt=str(ickt)
        return int(psspy.brndat(ibus,jbus,ickt,string='RATE')[1])
    def amps_branch(self,ibus,jbus,ickt):
        ibus=int(ibus);jbus=int(jbus);ickt=str(ickt)
        mva = psspy.brndat(ibus,jbus,ickt,string='RATE')[1]
        kv = int(psspy.busdat(int(ibus),'BASE')[1])
        return int(mva*1000/((3**(0.5))*kv))
    def pctmva_trf3(self,ibus,jbus,kbus,ickt):  #--------------   Tranformer 3 Windding   -------------
        ibus=int(ibus);jbus=int(jbus);kbus=int(kbus);ickt=str(ickt)
        return round(float(psspy.wnddat(ibus, jbus, kbus, str(ickt), string='PCTMVA')[1]),1)
    def p_trf3(self,ibus,jbus,kbus,ickt):
        ibus=int(ibus);jbus=int(jbus);kbus=int(kbus);ickt=str(ickt)
        return round(float(psspy.wnddt2(ibus, jbus, kbus,str(ickt), string='FLOW')[1].real),1)
    def q_trf3(self,ibus,jbus,kbus,ickt):
        ibus=int(ibus);jbus=int(jbus);kbus=int(kbus);ickt=str(ickt)
        return round(float(psspy.wnddt2(ibus, jbus, kbus,ickt, string='FLOW')[1].imag),1)
    def tap_trf3_pu(self,ibus,jbus,kbus,ickt):
        ibus=int(ibus);jbus=int(jbus);kbus=int(kbus);ickt=str(ickt)
        return round(float(psspy.wnddat(ibus, jbus, kbus,ickt, string='RATIO')[1]),5)
    def tap_trf3_num(self,ibus,jbus,kbus,ickt):
        ibus=int(ibus);jbus=int(jbus);kbus=int(kbus);ickt=str(ickt)
        tap_pu = float(psspy.wnddat(ibus, jbus, kbus,ickt, string='RATIO')[1])
        pos = int(psspy.wndint(ibus, jbus, kbus,ickt, string='NTPOSN')[1])
        rmin = float(psspy.wnddat(ibus, jbus, kbus,ickt, string='RMIN')[1])
        vol = float(psspy.wnddat(ibus, jbus, kbus,ickt, string='NOMV')[1])
        k = round(((rmin*(220 if vol>200 else 110)/vol-1)/(((pos+1)/2)-pos)),4)
        return int(round(((1-(tap_pu*(220 if vol>200 else 110)/vol))/k) + ((pos+1)/2),0))

    def sbase(self,ibus,jbus,kbus,ickt):
        ibus=int(ibus);jbus=int(jbus);kbus=int(kbus);ickt=str(ickt)
        s1_base = int(psspy.wnddat(ibus, jbus, kbus ,ickt, string='SBASE')[1])
        s2_base = int(psspy.wnddat(jbus, ibus, kbus ,ickt, string='SBASE')[1])
        if s1_base < s2_base:
            return s2_base
        else:
            return s1_base
    def p_machine(self,bus,id):  #--------------   Machine   -------------
        bus=int(bus);id=str(id)
        return float(psspy.macdat(bus,id,string='P')[1])
    def pmax_machine(self,bus,id):
        bus=int(bus);id=str(id)
        return float(psspy.macdat(bus,id,string='PMAX')[1])
    def sta_machine(self,bus,id):
        bus=int(bus);id=str(id)
        return int(psspy.macint(bus, id, string='STATUS')[1])
    #--------------   Load   ----------------
    def area_load(self,bus,id):
        bus=int(bus);id=str(id)
        return str(psspy.lodint(bus,id,string = 'AREA')[1])
    def owner_load(self,bus,id):
        bus=int(bus);id=str(id)
        return str(psspy.lodint(bus,id,string = 'OWNER')[1])
    def zone_load(self,bus,id):
        bus=int(bus);id=str(id)
        return str(psspy.lodint(bus,id,string = 'ZONE')[1])
    def p_load(self,bus,id):
        bus=int(bus);id=str(id)
        try:
            return round(float(psspy.loddt2(bus,id,'MVA','ACT')[1].real),2)
        except:
            print (bus)
    
    def q_load(self,bus,id):
        bus=int(bus);id=str(id)
        return round(float(psspy.loddt2(bus,id,'MVA','ACT')[1].imag),2)
    def sta_load(self,bus,id):
        bus=int(bus);id=str(id)
        return psspy.lodint(bus, id, string='STATUS')[1]
    def nxtbrn(self,bus):
        ibus = int(bus)
        vol = self.vol(ibus)
        nxtbrn =[]
        ierr = psspy.inibrn(ibus,2)
        while ierr==0:
            ierr,jbus,kbus,ickt = psspy.nxtbrn3(ibus)
            if ierr==0:
                vol2 = self.vol(jbus)
                if vol2 >= vol:
                    vol = vol2
                else:
                    vol = self.vol(ibus)
                nxtbrn.append([ibus,jbus,kbus,ickt,vol])
        return nxtbrn        
    def nxtmac(self,bus):
        ibus = int(bus)
        nxtmac =[]
        ierr = psspy.inimac(ibus)
        while ierr==0:
            ierr,id = psspy.nxtmac(ibus)
            if ierr==0:
                nxtmac.append([ibus,id])
        return nxtmac
    def mba_load(self,bus):
        bus=int(bus)
        brn = self.nxtbrn(bus)
        if len(brn) == 1:
            id = brn [0]
            ibus = id[0]
            jbus = id[1]
            kbus = id[2]
            ickt  = id[3]
            if kbus != 0:
                return float(self.sbase(ibus,jbus,kbus,ickt))
            else:
                return float(self.sbase_branch(ibus,jbus,ickt))
        elif len(brn) > 1:
            mva = 0
            for ids in brn:
                ibus = ids[0]
                jbus = ids[1]
                kbus = ids[2]
                ickt  = ids[3]
                if kbus != 0:
                    return float(self.sbase(ibus,jbus,kbus,ickt))
                else:
                    if mva > 0:
                        mva = float(self.sbase_branch(ibus,jbus,ickt))
            return mva
        else:
            return None
            
class fnsl_solved:
    def __init__(self):
        pss_api().hide_pg()
        ierr_fnsl = psspy.fnsl([0,0,0,1,1,0,99,0])
        ierr_solved = psspy.solved()
        pss_api().show_pg()
    
        if ierr_fnsl == 0 and ierr_solved == 0:
            self.ierr = 0
            self.ntf='Bai toan Hoi tu'
            return
        elif ierr_fnsl == 3 :
            self.ierr = 3
            self.ntf = '\nBài toán bị tách đảo'
            return
        elif ierr_fnsl == 4 :
            treeobj = psspy.treedat()
            if treeobj['island_busnum'] != []:
                report = treeobj['island_busnum'][0]
                if len(report) == 1 and psspy.dscn(report[0]) == 0:
                    self.ierr = fnsl_solved().ierr
                    self.ntf = fnsl_solved().ntf
                else:
                    self.ierr = 4
                    self.ntf = '\nCác nút bị tách đảo '+ ' '.join([str(k)for k in report])
            else:
                self.ierr = 0
                self.ntf='Bai toan Hoi tu'
            return
        else:
            self.ierr = 9
            self.ntf = '\nBài toán không hội tụ'
            return
##########-------------------------------------Bus----------------------------------###########
class bus:
    def __init__(self):
        # Bus Data - Integer
        inum = psspy.abusint(0, 2, string='number')[1]
        izones = psspy.abusint(0, 2, string='zone')[1]
        iowner = psspy.abusint(0, 2, string='owner')[1]
        # Name Bus Data - Character
        cname = psspy.abuschar(0, 2, string= 'name')[1]
        #Name Bus Data - Real
        rvol = psspy.abusreal(0, 2, string = 'base')[1]

        data = []
        for i in range(0,len(inum[0])):
            data.append([i,inum[0][i],cname[0][i],int(rvol[0][i]),izones[0][i],iowner[0][i]])
        self.title = ['Stt','Bus_number','Bus_name','Voltage','Zone','Owner']

        data = sort_data(data,3,1)
        self.bus_220 = [i[1] for i in data if i[3] == 220]
        self.data = data

##########-------------------------------------Machine----------------------------------###########
class machine:
    def __init__(self):
        # Machine Data - Integer
        inum = psspy.amachint(0, 4, string='number')[1]
        istatus = psspy.amachint(0, 4, string='status')[1]

        # Name Machine Data - Character
        cname = psspy.amachchar(0, 4, string= 'name')[1]
        cid = psspy.amachchar(0, 4, string= 'ID')[1]

        #Name Machine Data - Real
        rpgen = psspy.amachreal(0, 4, string = 'PGEN')[1]
        rpmax = psspy.amachreal(0, 4, string = 'PMAX')[1]
        rpmin = psspy.amachreal(0, 4, string = 'PMIN')[1]

        self.title = ['Stt','Bus_number','Bus_name','ID','Status','PGEN','PMax','PMin','NumOwner','Owner','NumZone','Zone']
        data = []
        for i in range(0,len(inum[0])):
            ibus = int(inum[0][i])
            obusint = psspy.busint(ibus,string = 'OWNER')[1]
            cownnam = psspy.ownnam(obusint)[1]
            zbusint = psspy.busint(ibus,string = 'ZONE')[1]
            czonnam = psspy.zonnam(zbusint)[1]
            data.append([i,inum[0][i],cname[0][i],cid[0][i],istatus[0][i],rpgen[0][i],rpmax[0][i],rpmin[0][i],obusint,cownnam,zbusint,czonnam])
        self.data = data 
        
        # ====> Dòng code chuyển đổi <====
        # Dòng này tạo ra một thuộc tính mới là list các dictionary
        self.data_dict = [dict(zip(self.title, row)) for row in self.data]
        
##########-------------------------------------Shunt----------------------------------###########
class shunt:
    def __init__(self):
        # Shunt Data - Integer
        inum = psspy.aswshint(0, 4, string='number')[1]
        istatus = psspy.aswshint(0, 4, string='status')[1]
        izones = psspy.aswshint(0, 4, string='zone')[1]
        iowner = psspy.aswshint(0, 4, string='owner')[1]

        # Name Shunt Data - Character
        cname = psspy.aswshchar(0, 4, string= 'name')[1]

        #Name Shunt Data - Real
        rvol = psspy.aswshreal(0, 4, string = 'BASE')[1]
        rmvar = psspy.aswshreal(0, 4, string = 'BSWNOM')[1]
        rstep1 = psspy.aswshreal(0, 4, string = 'BSTPBLOCK1')[1]

        self.title = ['Stt','Bus_number','Bus_name','Status','Zone','Owner','Voltage','MVAR', 'Step1' ]
        data = []
        for i in range(0,len(inum[0])):
            data.append([i,inum[0][i],cname[0][i],istatus[0][i],izones[0][i],iowner[0][i],rvol[0][i],rmvar[0][i],rstep1[0][i]])
            self.data = data

##########-------------------------------------Branch----------------------------------###########
class branch:
    def __init__(self):
        sid = 0
        owner = 1
        ties = 3
        flag = 2
        entry = 1
        # Branch Data - Integer
        ifromnum = psspy.abrnint(sid,owner,ties,flag,entry, string='FROMNUMBER')[1]
        itonum = psspy.abrnint(sid,owner,ties,flag,entry, string='TONUMBER')[1]
        istatus = psspy.abrnint(sid,owner,ties,flag,entry, string='STATUS')[1]
        imeternumber = psspy.abrnint(sid,owner,ties,flag,entry, string='METERNUMBER')[1]

        # Name Branch Data - Character
        icid = psspy.abrnchar(sid,owner,ties,flag,entry, string= 'ID')[1]
        cfromname = psspy.abrnchar(sid,owner,ties,flag,entry, string= 'FROMNAME')[1]
        ctoname = psspy.abrnchar(sid,owner,ties,flag,entry, string= 'TONAME')[1]

        # Name Branch Data - Real
        rmw = psspy.abrnreal(sid,owner,ties,flag,entry, string = 'P')[1]
        rmvar = psspy.abrnreal(sid,owner,ties,flag,entry, string = 'Q')[1]
        rlength = psspy.abrnreal(sid,owner,ties,flag,entry, string = 'LENGTH')[1]
        rrate= psspy.abrnreal(sid,owner,ties,flag,entry, string = 'RATE')[1]
        ramps = psspy.abrnreal(sid,owner,ties,flag,entry, string = 'AMPS')[1]
        rpctamp = psspy.abrnreal(sid,owner,ties,flag,entry, string = 'PCTRATE')[1]
        rpctmva = psspy.abrnreal(sid,owner,ties,flag,entry, string = 'PCTMVARATE')[1]

        self.title = ['Vol','From_bus_number','To_bus_number','From_bus_name','To_bus_name','ID','Status','Length',  \
                        'Amps','Rate','PctA','PctMVA','MW','MVAr', 'METERNUMBER' ]
        data= []
        for i in range(0,len(ifromnum[0])):
            ibus = int(ifromnum[0][i])
            inums = str(ifromnum[0][i]) + "_" + str(itonum[0][i]) + "_" + str(int(icid[0][i]))
            ivol = int(psspy.busdat(ibus,'BASE')[1])
            data.append([ivol,ifromnum[0][i],itonum[0][i],cfromname[0][i],ctoname[0][i],icid[0][i],istatus[0][i], \
                        rlength[0][i],ramps[0][i],rrate[0][i],rpctamp[0][i],rpctmva[0][i],rmw[0][i],rmvar[0][i],imeternumber[0][i],inums])

        data = sort_data(data,0,1)
        self.data = data        
        # ====> Dòng code chuyển đổi <====
        # Dòng này tạo ra một thuộc tính mới là list các dictionary
        self.data_dict = [dict(zip(self.title, row)) for row in self.data]
##########-------------------------------------Tranformer Two Winding----------------------------------###########
class two_winding:
    def __init__(self):
        sid = 0
        owner = 1
        ties = 3
        flag = 6
        entry = 1
        # Tranformer Two Winding Data - Integer
        ifromnum = psspy.abrnint(sid,owner,ties,flag,entry, string='FROMNUMBER')[1]
        itonum = psspy.abrnint(sid,owner,ties,flag,entry, string='TONUMBER')[1]
        istatus = psspy.abrnint(sid,owner,ties,flag,entry, string='STATUS')[1]
        imeternumber = psspy.abrnint(sid,owner,ties,flag,entry, string='METERNUMBER')[1]

        # Name Tranformer Two Winding Data - Character
        cid = psspy.abrnchar(sid,owner,ties,flag,entry, string= 'ID')[1]
        cfromname = psspy.abrnchar(sid,owner,ties,flag,entry, string= 'FROMNAME')[1]
        ctoname = psspy.abrnchar(sid,owner,ties,flag,entry, string= 'TONAME')[1]

        # Name Tranformer Two Winding Data - Real
        rmw = psspy.abrnreal(sid,owner,ties,flag,entry, string = 'P')[1]
        rmvar = psspy.abrnreal(sid,owner,ties,flag,entry, string = 'Q')[1]
        rrate= psspy.abrnreal(sid,owner,ties,flag,entry, string = 'RATE')[1]
        ramps = psspy.abrnreal(sid,owner,ties,flag,entry, string = 'AMPS')[1]
        rpctamp = psspy.abrnreal(sid,owner,ties,flag,entry, string = 'PCTRATE')[1]
        rpctmva = psspy.abrnreal(sid,owner,ties,flag,entry, string = 'PCTMVARATE')[1]

        self.title = ['Vol','From_bus_number','To_bus_number','From_bus_name','To_bus_name','ID','Status',\
                        'Amps','Rate','PctA','PctMVA','MW','MVAr','METERNUMBER','NUMBER'  ]
        data = []
        data_load =[]
        for i in range(0,len(ifromnum[0])):
            ibus = int(ifromnum[0][i])
            jbus = int(itonum[0][i])
            inums = str(ifromnum[0][i]) + "_" + str(itonum[0][i]) + "_" + str(cid[0][i])
            ivol_w1 = int(psspy.busdat(ibus,'BASE')[1])
            ivol_w2 = int(psspy.busdat(jbus,'BASE')[1])
            if ivol_w1 > ivol_w2:
                ivol = ivol_w1
            else:
                ivol = ivol_w2
            data.append([ivol,ifromnum[0][i],itonum[0][i],cfromname[0][i],ctoname[0][i],cid[0][i],istatus[0][i], \
                        ramps[0][i],rrate[0][i],rpctamp[0][i],rpctmva[0][i],rmw[0][i],rmvar[0][i],imeternumber[0][i],inums])
            data_load.append([ifromnum[0][i],itonum[0][i],rrate[0][i]])

        data = sort_data(data,0,1)
        self.data = data
        self.data_load = data_load
        # ====> Dòng code chuyển đổi <====
        # Dòng này tạo ra một thuộc tính mới là list các dictionary
        self.data_dict = [dict(zip(self.title, row)) for row in self.data]
##########-------------------------------------Tranformer Three Winding----------------------------------###########
class three_winding:
    def __init__(self):
        # Tranformer Three Winding- Data - Integer
        sid = 0;owner = 2;ties = 1;flag = 3;entry = 2
        iwind1num = psspy.awndint(sid,owner,ties,flag,entry, string='WIND1NUMBER')[1]
        iwind2num = psspy.awndint(sid,owner,ties,flag,entry, string='WIND2NUMBER')[1]
        iwind3num = psspy.awndint(sid,owner,ties,flag,entry, string='WIND3NUMBER')[1]
        ictrbus = psspy.awndint(sid,owner,ties,flag,entry, string='ICONTNUMBER')[1]
        itap = psspy.awndint(sid,owner,ties,flag,entry, string='NTPOSN')[1]
        istatus = psspy.awndint(sid,owner,ties,flag,entry, string='STATUS')[1]
        inonmeternumber = psspy.awndint(sid,owner,ties,flag,entry, string='NMETERNUMBER') [1]
        iwind = psspy.awndint(sid,owner,ties,flag,entry, string = 'WNDNUM')[1]
        # Name Tranformer Three Winding- Data - Character
        ccid = psspy.awndchar(sid,owner,ties,flag,entry, string= 'ID')[1]
        cname = psspy.awndchar(sid,owner,ties,flag,entry, string= 'WNDBUSNAME')[1]
        cwind1name = psspy.awndchar(sid,owner,ties,flag,entry, string= 'WIND1NAME')[1]
        cwind2name = psspy.awndchar(sid,owner,ties,flag,entry, string= 'WIND2NAME')[1]
        cwind3name = psspy.awndchar(sid,owner,ties,flag,entry, string= 'WIND3NAME')[1]

        # Name Tranformer Three Winding- Data - Real
        rmw = psspy.awndreal(sid,owner,ties,flag,entry, string = 'P')[1]
        rmvar = psspy.awndreal(sid,owner,ties,flag,entry, string = 'Q')[1]
        rmva = psspy.awndreal(sid,owner,ties,flag,entry, string = 'MVA')[1]
        rrate= psspy.awndreal(sid,owner,ties,flag,entry, string = 'RATE')[1]
        ramps = psspy.awndreal(sid,owner,ties,flag,entry, string = 'AMPS')[1]
        rpctamp = psspy.awndreal(sid,owner,ties,flag,entry, string = 'PCTRATE')[1]
        rpctmva = psspy.awndreal(sid,owner,ties,flag,entry, string = 'PCTMVARATE')[1]
        rrmax = psspy.awndreal(sid,owner,ties,flag,entry, string = 'RMAX')[1]
        rrmin = psspy.awndreal(sid,owner,ties,flag,entry, string = 'RMIN')[1]
        rnvol = psspy.awndreal(sid,owner,ties,flag,entry, string = 'NOMV')[1]
        rstep = psspy.awndreal(sid,owner,ties,flag,entry, string = 'RATIO')[1]
        rploss = psspy.awndreal(sid,owner,ties,flag,entry, string = 'PLOSS')[1]
        rqloss = psspy.awndreal(sid,owner,ties,flag,entry, string = 'QLOSS')[1]
    #            inor_vol_w2 = psspy.awndreal(sid,owner,ties,flag,entry, string = 'STEP')[1]

        self.title = ['Base Vol','Name_MBA','W1_number','W2_number','W3_number','ID','Sta','Ctr Bus','Rate','Vol', \
                    'Vol2','Rmax','Rmin','TAP','Step','Amps','MVA','PctA','PctMVA','MW','MVAr', 'NMETER', 'NUMBER' ]
        data = []
        data_load=[]
        for i in  range(0, len(iwind1num[0])):
            ibus = int(iwind1num[0][i])
            jbus = int(iwind2num[0][i])
            kbus = int(iwind3num[0][i])
            wind_trf3num = int(iwind[0][i])
            if wind_trf3num == 1:
                inor_vol_w2 = int(rnvol[0][i+1])
                inums = str(ibus) + "_" + str(jbus) + "_" + str(kbus) + "_" + str(int(ccid[0][i]))
                basevol_w1 = int(psspy.busdat(ibus,'BASE')[1])
                basevol_w2 = int(psspy.busdat(jbus,'BASE')[1])
                if basevol_w1 > basevol_w2:
                    basevol = basevol_w1
                else:
                    basevol = basevol_w2
                data.append([basevol,cname[0][i],iwind1num[0][i],iwind2num[0][i],iwind3num[0][i],ccid[0][i],istatus[0][i], \
                            ictrbus[0][i],rrate[0][i],rnvol[0][i],inor_vol_w2,rrmax[0][i],rrmin[0][i],itap[0][i],rstep[0][i],ramps[0][i], \
                            rmva[0][i],rpctamp[0][i],rpctmva[0][i],rmw[0][i],rmvar[0][i],inonmeternumber[0][i],inums,wind_trf3num])
                data_load.append([iwind2num[0][i],iwind3num[0][i],rrate[0][i]])

        data = sort_data(data,22,0)
        data = sort_data(data,7,1)
        self.data = data

        self.trf_220 = [i for i in data if i[7]== 220]
        self.data_load = data_load
                
        # ====> Dòng code chuyển đổi <====
        # Dòng này tạo ra một thuộc tính mới là list các dictionary
        self.data_dict = [dict(zip(self.title, row)) for row in self.data]
        
##########-------------------------------------Load----------------------------------###########
class load:
    def __init__(self):
        load_trf_trf3 = three_winding().data_load
        load_trf_trf2 = two_winding().data_load
        # Load Data - Integer
        inum = psspy.aloadint(0, 4, string='number')[1]
        istatus = psspy.aloadint(0, 4, string='status')[1]
        izones = psspy.aloadint(0, 4, string='zone')[1]
        iowner = psspy.aloadint(0, 4, string='owner')[1]
        # Name Load Data - Character
        cname = psspy.aloadchar(0, 4, string= 'name')[1]
        ccid = psspy.aloadchar(0, 4, string= 'ID')[1]
        #Name Load Data - Complex
        xload = psspy.aloadcplx(0, 4, string = 'mvaact')[1]

        self.title = ['Stt','Bus_number','Bus_name','ID','Status','Zone','Rate','PLoad','QLoad']
        data = []
        for i in range(0,len(inum[0])):
            ibus = int(inum[0][i])
            if str(ibus)[-1:] != '0':
                xloadp = float(xload[0][i].real)
                xloadq = float(xload[0][i].imag)
                load_rate = ''
                try:
                    load_rate = int(load_trf_trf2[list([j[1] for j in load_trf_trf2]).index(ibus)][2])
                except ValueError:
                    try:
                        load_rate = int(load_trf_trf3[list([j[0] for j in load_trf_trf3]).index(ibus)][2])
                    except ValueError:
                        try:
                            load_rate = int(load_trf_trf3[list([j[1] for j in load_trf_trf3]).index(ibus)][2])
                        except ValueError:
                            load_rate = ''
                data.append([i+1,ibus,cname[0][i],istatus[0][i],ccid[0][i],izones[0][i],load_rate,xloadp,xloadq])

        self.data = data
                
        # ====> Dòng code chuyển đổi <====
        # Dòng này tạo ra một thuộc tính mới là list các dictionary
        self.data_dict = [dict(zip(self.title, row)) for row in self.data]
        
