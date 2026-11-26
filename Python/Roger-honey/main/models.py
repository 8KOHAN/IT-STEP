from django.db import models


class Complaint(models.Model):
    class Topic(models.TextChoices):
        PRODUCT_QUALITY = "product_quality", "Якість продукції"
        ORDER_PAYMENT = "order_payment", "Замовлення та оплата"
        DELIVERY = "delivery", "Доставка"
        SERVICE = "service", "Обслуговування"
        WEBSITE = "website", "Робота сайту"
        OTHER = "other", "Інше"

    class Status(models.TextChoices):
        NEW = "new", "Нова"
        IN_PROGRESS = "in_progress", "В опрацюванні"
        RESOLVED = "resolved", "Вирішена"
        REJECTED = "rejected", "Відхилена"

    full_name = models.CharField(max_length=120, verbose_name="Ваше ім'я")
    email = models.EmailField(verbose_name="Електронна пошта")
    phone = models.CharField(max_length=32, blank=True, verbose_name="Телефон")
    topic = models.CharField(
        max_length=24,
        choices=Topic.choices,
        verbose_name="Тема скарги",
    )
    order_number = models.CharField(
        max_length=64,
        blank=True,
        verbose_name="Номер замовлення",
    )
    message = models.TextField(verbose_name="Опис ситуації")
    status = models.CharField(
        max_length=16,
        choices=Status.choices,
        default=Status.NEW,
        verbose_name="Статус",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Створено")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Оновлено")

    class Meta:
        ordering = ("-created_at",)
        verbose_name = "Скарга"
        verbose_name_plural = "Скарги"
        constraints = [
            models.CheckConstraint(
                condition=~models.Q(full_name=""),
                name="complaint_name_not_empty",
            ),
            models.CheckConstraint(
                condition=~models.Q(message=""),
                name="complaint_message_not_empty",
            ),
        ]
        indexes = [
            models.Index(
                fields=["status", "-created_at"],
                name="complaint_status_created_idx",
            ),
        ]

    def __str__(self):
        return f"Скарга від {self.full_name} — {self.get_topic_display()}"
