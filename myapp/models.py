from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.IntegerField()
    image = models.ImageField(upload_to='products/', null=True, blank=True)

    def __str__(self):
        return self.name


class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=200)
    quantity = models.IntegerField(default=1)



# from django.db import models

# # Create your models here.

# from django.db import models

# class Product(models.Model):
#     name = models.CharField(max_length=200)
#     price = models.IntegerField()
#     image = models.ImageField(upload_to='products/')
#     stock = models.IntegerField(default=0)

#     def __str__(self):
#         return self.name


# class Order(models.Model):
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)
#     customer_name = models.CharField(max_length=200)
#     quantity = models.IntegerField()
#     date = models.DateTimeField(auto_now_add=True)


#     from django.db import models
# from django.db import models

# class Product(models.Model):
#     name = models.CharField(max_length=200)
#     price = models.IntegerField()
#     image = models.ImageField(upload_to='products/', default='default.jpg')  # 👈 yaha

#     def __str__(self):
#         return self.name