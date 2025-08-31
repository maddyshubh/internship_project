from rest_framework import serializers

from .models import *

class ListItemSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())   
    class Meta:
        model = ListItem
        fields = '__all__'


class CheckListSerializer(serializers.ModelSerializer):
    items = ListItemSerializer(source='listitem_set', many=True, read_only=True)
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())

    class Meta:
        model = CheckList
        fields = '__all__'
   

class TestSerializer(serializers.ModelSerializer):
    testtitle = serializers.CharField(required=True, write_only=True)
    testtitle2 = serializers.CharField(required=True, write_only=True)
    
    class Meta:
        model = testmodel
        fields = [
            'testtitle',
            'testtitle2',
            
        ]
        

    def create(self, validated_data):
        testtitle = validated_data.get('testtitle')
        testtitle2 = validated_data.get('testtitle2')
   

        if len(testtitle2)>1:
            user = testmodel(testtitle=testtitle, testtitle2=testtitle2)
            user.save()
            return user
        else:
            raise serializers.ValidationError({
                'error': 'Both passwords must match'
            })



class trialSerializer(serializers.ModelSerializer):

    class Meta:
        model = testmodel
        fields = '__all__'


class CreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = newuser
        fields = '__all__'