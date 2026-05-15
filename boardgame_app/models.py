from django.db import models
from django.contrib.auth.models import User

class Boardgame(models.Model):
    """Variable fields: name(str), age_limit(str), publisher(str),
    year_published(int), players(str), play_time(int)
    is_loaned(boolean).
    Shows creation time and time for each modification. """

    name = models.CharField(max_length=30)
    age_limit= models.CharField(max_length=3)  # Example 14+
    publisher = models.CharField(max_length=20)
    year_published = models.IntegerField()
    players = models.CharField(max_length=3) # Examples 1-4, 2
    play_time = models.CharField(max_length=7)
    is_loaned = models.BooleanField(default=False)

    date_added = models.DateTimeField(auto_now_add=True)
    date_modified = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        """ Returns a string presentation of the object"""

        return f'{self.name}. Publisher: {self.publisher}, '\
               f'{self.year_published} '\
               f'Availability: {"Loaned" if self.is_loaned else "Free"}'


class Loan_record(models.Model):
    """ An entry that will be saved and is related to a boardgame when 
    it is loaned. Will be overwritten as a review when returning the game."""
    loaned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    # would be derived from User in a view that creates this entry.
    message = models.TextField()      
    # For example estimated time of returning (placeholder instruction?). 
    # Can be overwritten as a review when returning the game(forms)default
    boardgame = models.ForeignKey(Boardgame, on_delete=models.CASCADE)
    is_returned = models.BooleanField(default=False)         
    # Is the game returned, defaults to false since when this entry is made,
    # the game is being loaned. Change in forms when returning the game.
    date_added = models.DateTimeField(auto_now_add=True)
    date_modified = models.DateTimeField(auto_now=True)
                
    def __str__(self):
        """ Returns a string representation of the entry based on whether
        the game is returned or not."""

        yes_returned = f'Returning date: {self.date_modified}'
        not_returned = f'Date of loan: {self.date_added}'

        return  f'Boardgame {self.boardgame.name} is currently ' \
                f'{"free" if self.is_returned else "loaned"}.\n'\
                f'{self.loaned_to} wrote:\n{self.message}\n'\
                f'{yes_returned if self.is_returned else not_returned}'
