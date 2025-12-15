
class PostEquipPreparationMaster(models.Model):
	
	post_equip_name = models.CharField(max_length=100,)
	description = models.CharField(max_length=100,blank=True, null=True ,)


class PostEquip_preparation(models.Model):
    post_preparation=models.ManyToManyField(PostEquipPreparationMaster,blank=True,null=True, related_name='post_equip_prepareds_for')
    
class SessionNote(models.Model):
    time = models.TimeField(blank=True, null=True)
    plan = models.TextField(blank=True, null=True)
    intervention = models.TextField(blank=True, null=True)
    evalution = models.TextField(blank=True, null=True) 
    
class CannulationNurse(models.Model):
	nurse_name = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

    
class Incident(models.Model):
    session = models.ForeignKey(SessionNote,on_delete=models.CASCADE,related_name='incidents',blank=True,null=True)
    time = models.TimeField(blank=True, null=True)
    type = models.CharField(max_length=100, blank=True, null=True)   
    description = models.TextField(blank=True, null=True)
    unusual_event = models.BooleanField(default=False,blank=True, null=True)
    discarded = models.BooleanField(default=False,blank=True, null=True)
    
    
    
    

