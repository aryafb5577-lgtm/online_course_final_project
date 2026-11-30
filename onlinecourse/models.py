
class Question(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    content = models.CharField(max_length=200)
    grade = models.IntegerField(default=50)

    def __str__(self):
        return self.content

    @property
    def text(self):
        return self.content

    def is_get_score(self, selected_ids):
        selected_ids = {
            item.pk if isinstance(item, Choice) else int(item)
            for item in selected_ids
        }

        correct_ids = set(
            self.choice_set.filter(is_correct=True)
            .values_list("id", flat=True)
        )

        return bool(correct_ids) and selected_ids == correct_ids


class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    content = models.CharField(max_length=200)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.content

    @property
    def text(self):
        return self.content


class Submission(models.Model):
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE)
    choices = models.ManyToManyField(Choice)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Submission #{self.pk}"

