def findDecision(obj): #obj[0]: sepal_length, obj[1]: sepal_width, obj[2]: petal_length, obj[3]: petal_width
   # {"feature": "petal_length", "instances": 96, "metric_value": 1.585, "depth": 1}
   if obj[2]>2.0021758869678576:
      # {"feature": "petal_width", "instances": 64, "metric_value": 1.0, "depth": 2}
      if obj[3]<=1.7:
         # {"feature": "sepal_length", "instances": 34, "metric_value": 0.4306, "depth": 3}
         if obj[0]>4.9:
            # {"feature": "sepal_width", "instances": 32, "metric_value": 0.3373, "depth": 4}
            if obj[1]<=2.8:
               return '2'
            elif obj[1]>2.8:
               return '2'
            else:
               return '2'
         elif obj[0]<=4.9:
            # {"feature": "sepal_width", "instances": 2, "metric_value": 1.0, "depth": 4}
            if obj[1]>2.4:
               return '3'
            elif obj[1]<=2.4:
               return '2'
            else:
               return '3'
         else:
            return '2'
      elif obj[3]>1.7:
         # {"feature": "sepal_length", "instances": 30, "metric_value": 0.2108, "depth": 3}
         if obj[0]>5.9:
            return '3'
         elif obj[0]<=5.9:
            # {"feature": "sepal_width", "instances": 6, "metric_value": 0.65, "depth": 4}
            if obj[1]<=3.0:
               return '3'
            elif obj[1]>3.0:
               return '2'
            else:
               return '3'
         else:
            return '3'
      else:
         return '3'
   elif obj[2]<=2.0021758869678576:
      return '1'
   else:
      return '1'
