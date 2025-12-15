from .models import *
from datetime import datetime
import random
import string

# class IdGenSetUp(models.Model):
#     app_name = models.ForeignKey(AppRegistration, on_delete=models.CASCADE, related_name='app_name_registration',null=True,blank=True)
#     model_name = models.OneToOneField(ModelRegistration, on_delete=models.CASCADE, related_name='model_name_idgsu')
#     prefix = models.CharField(max_length=10, )
#     id_padding = models.PositiveIntegerField()
#     SUFFIX_TYPE = (
#         ('alpha_numeric', 'Alpha Numeric'),
#         ('alpha', 'Alpha'),
#         ('numeric', 'Numeric'),
#         ('YYYYMMDD', 'YYYYMMDD'),
#         ('YYMMDD', 'YYMMDD'),
#         ('YYMM', 'YYMM')
#     )
#     suffix_type = models.CharField(max_length=15, choices=SUFFIX_TYPE)
#     suffix_length = models.PositiveIntegerField()
#     branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
#     created_by = models.ForeignKey(User, related_name='IdGenSetUp_created_by', on_delete=models.CASCADE,null=True)
#     updated_by = models.ForeignKey(User, related_name='IdGenSetUp_updated_by', on_delete=models.CASCADE,null=True)
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)

#     def __str__(self):
#         return str(self.prefix)


# class IdGeneration(models.Model):
#     id_gen_setup=models.ForeignKey(IdGenSetUp, on_delete=models.CASCADE,null=True,blank=True)
#     next_id = models.CharField(max_length=100, )
#     current_id = models.CharField(max_length=100, )
#     previous_id = models.CharField(max_length=100, )
#     branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
#     created_by = models.ForeignKey(User, related_name='IdGeneration_created_by', on_delete=models.CASCADE,null=True)
#     updated_by = models.ForeignKey(User, related_name='IdGeneration_updated_by', on_delete=models.CASCADE,null=True)
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)

#     def __str__(self):
#         return f'Next Id {self.next_id} | Current Id {self.current_id} | Previous Id {self.previous_id}



# def generate_unique_id(model_name):
#     # Retrieve ID generation setup for the given model
#     record = IdGenSetUp.objects.filter(model_name__model_name=model_name).first()
#     if not record:
#         return None  # No configuration found
#     # Extract details
#     prefix = record.prefix
#     suffix_type = record.suffix_type
#     suffix_length = record.suffix_length  # Suffix length from setup
#     id_padding = record.id_padding        # Padding length for ID
#     # Get the last generated ID for the given setup
#     previous_id_record = IdGeneration.objects.filter(id_gen_setup_id=record.id).last()
#     if previous_id_record:
#         previous_id = previous_id_record.current_id
#     else:
#         previous_id='1'
#     # Generate the date suffix if applicable
#     date_suffix = ""
#     if suffix_type in ['YYYYMMDD', 'YYMMDD', 'YYMM']:
#         date_format = suffix_type.replace("YYYY", "%Y").replace("YY", "%y").replace("MM", "%m").replace("DD", "%d")
#         date_suffix = datetime.now().strftime(date_format)
#     # Truncate the date suffix if needed
#     if suffix_length and len(date_suffix) > suffix_length:
#         date_suffix = date_suffix[:suffix_length]
#     # Increment the previous ID to get the current ID
#     current_id = int(previous_id[-id_padding:]) + 1  # Ensure correct integer operation
#     unique_number = str(current_id).zfill(id_padding)  # Ensure proper padding
#     # Construct final unique ID
#     unique_id = f"{prefix}{date_suffix}{unique_number}" 
#     # Generate the next ID by incrementing the numeric part
#     next_id_number = int(unique_id[-id_padding:]) + 1  # Increment for next ID
#     next_id = f"{prefix}{date_suffix}{str(next_id_number).zfill(id_padding)}"

#     # Save the generated ID to the database
#     create_update = to_save_generated_id(
#         id_gen_setup_id=record.id,
#         previous_id=previous_id,
#         current_id=unique_id,  # Pass the numeric value, not the formatted ID
#         next_id=next_id,
#         branch_id=record.branch,
#     )

#     if create_update:
#         return unique_id
#     else:
#         print("Error in generating ID")
#         raise ValueError("Error in generating ID")


def get_id_setup(model_name):
    """Retrieve ID generation setup for the given model."""
    return IdGenSetUp.objects.filter(model_name__model_name=model_name).first()

def get_last_generated_id(id_gen_setup_id):
    """Retrieve the last generated ID for the given setup."""
    previous_id_record = IdGeneration.objects.filter(id_gen_setup_id=id_gen_setup_id).last()
    return previous_id_record.current_id if previous_id_record else 0  # Return None if no previous record

def generate_date_suffix(suffix_type, suffix_length):
    """Generate a suffix based on the configuration."""
    
    if suffix_type in ['YYYYMMDD', 'YYMMDD', 'YYMM']:
        date_format = suffix_type.replace("YYYY", "%Y").replace("YY", "%y").replace("MM", "%m").replace("DD", "%d")
        suffix = datetime.now().strftime(date_format)
    
    elif suffix_type == 'alpha_numeric':
        suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=suffix_length))
    
    elif suffix_type == 'alpha':
        suffix = ''.join(random.choices(string.ascii_uppercase, k=suffix_length))
    
    elif suffix_type == 'numeric':
        suffix = ''.join(random.choices(string.digits, k=suffix_length))
    
    else:
        suffix = ""

    # Truncate if needed
    return suffix[:suffix_length] if suffix_length and len(suffix) > suffix_length else suffix

# def generate_unique_number(previous_id, id_padding, current_date_suffix):
#     """Generate the next sequential number with padding, resetting when the date changes."""

#     if not previous_id:
#         return str(1).zfill(id_padding)  # If no previous ID, start from 01

#     # Extract previous date suffix from the last generated ID
#     previous_date_suffix = previous_id[len(previous_id) - id_padding - len(current_date_suffix): -id_padding]
#     # If the date has changed, reset counter to 01
#     if previous_date_suffix != current_date_suffix:
#         return str(1).zfill(id_padding)
    
#     # Otherwise, increment from the last number
#     current_id = int(previous_id[-id_padding:]) + 1  
#     return str(current_id).zfill(id_padding)  # Pad with leading zeros
def generate_unique_number(previous_id, id_padding, date_suffix, suffix_type):
    """Generate the next sequential number with padding, resetting when the date changes."""
    
    if not previous_id:
        return str(1).zfill(id_padding)  # If no previous ID, start from 01

    previous_date_suffix = previous_id[len(previous_id) - id_padding - len(date_suffix): -id_padding]

    # Reset counter only if date-based suffix is used and the date has changed
    if suffix_type in ['YYYYMMDD', 'YYMMDD', 'YYMM'] and previous_date_suffix != date_suffix:
        return str(1).zfill(id_padding)
    
    # Otherwise, continue incrementing
    current_id = int(previous_id[-id_padding:]) + 1  
    return str(current_id).zfill(id_padding)  # Pad with leading zeros

def save_generated_id(record, previous_id, unique_id, next_id):
    """Save or update the generated ID in the database."""
    return to_save_generated_id(
        id_gen_setup_id=record.id,
        previous_id=previous_id,
        current_id=unique_id,
        next_id=next_id,
        branch_id=record.branch,
    )

def generate_unique_id(model_name):
    """Main function to generate a unique ID."""
    record = get_id_setup(model_name)
    print('id_record',record)
    if not record:
        print(f"No ID generation setup found for model: {model_name}")
        return None  # No configuration found

    prefix = record.prefix
    suffix_type = record.suffix_type
    suffix_length = record.suffix_length
    id_padding = record.id_padding  

    previous_id = get_last_generated_id(record.id)
    date_suffix = generate_date_suffix(suffix_type, suffix_length)

    # Generate number based on whether the date has changed
    unique_number = generate_unique_number(previous_id, id_padding, date_suffix, suffix_type)

    # Construct the final ID
    unique_id = f"{prefix}{date_suffix}{unique_number}"

    # Prepare the next ID
    next_id_number = int(unique_number) + 1
    next_id = f"{prefix}{date_suffix}{str(next_id_number).zfill(id_padding)}"

    if save_generated_id(record, previous_id, unique_id, next_id):
        return unique_id
    else:
        raise ValueError("Error in generating ID")
def to_save_generated_id(id_gen_setup_id, previous_id, current_id, next_id, branch_id, created_by_id=None, updated_by_id=None):
    # Retrieve last record for given setup
    # print(f'============================={previous_id},{current_id},{next_id}')
    record = IdGeneration.objects.filter(id_gen_setup_id=id_gen_setup_id).last()

    if record:  # If record exists, update it
        record.previous_id = previous_id
        record.current_id = str(current_id)  # Store as string in the database
        record.next_id = next_id
        record.updated_by_id = updated_by_id
        record.save()
    else:  # Otherwise, create a new record
        data = IdGeneration(
            id_gen_setup_id=id_gen_setup_id,
            previous_id=previous_id,
            current_id=str(current_id),  # Ensure stored as string
            branch=branch_id,
            next_id=next_id,
            created_by_id=created_by_id,
            updated_by_id=updated_by_id
        )
        data.save()

    return True