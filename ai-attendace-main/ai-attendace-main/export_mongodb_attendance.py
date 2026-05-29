import pymongo
import pandas as pd
from datetime import datetime

try:
    # Connect to MongoDB
    client = pymongo.MongoClient('mongodb://localhost:27017/')
    
    print("=== Connected to MongoDB ===\n")
    
    # List all databases
    dbs = client.list_database_names()
    print(f"Databases found: {dbs}\n")
    
    attendance_found = False
    
    for db_name in dbs:
        if db_name not in ['admin', 'local', 'config']:
            print(f"📁 Database: {db_name}")
            db = client[db_name]
            collections = db.list_collection_names()
            print(f"   Collections: {collections}")
            
            for collection_name in collections:
                # Look for attendance-related collections
                if any(keyword in collection_name.lower() for keyword in ['attend', 'record', 'log', 'entry']):
                    print(f"\n   📊 Collection: {collection_name}")
                    collection = db[collection_name]
                    
                    # Get all data
                    data = list(collection.find({}))
                    
                    if data:
                        attendance_found = True
                        print(f"   ✅ Found {len(data)} attendance records")
                        
                        # Convert to DataFrame
                        df = pd.DataFrame(data)
                        
                        # Remove MongoDB _id field
                        if '_id' in df.columns:
                            df = df.drop('_id', axis=1)
                        
                        # Save to files
                        csv_file = f'attendance_{db_name}_{collection_name}.csv'
                        excel_file = f'attendance_{db_name}_{collection_name}.xlsx'
                        
                        df.to_csv(csv_file, index=False)
                        df.to_excel(excel_file, index=False)
                        
                        print(f"   📄 Exported to:")
                        print(f"      - {csv_file}")
                        print(f"      - {excel_file}")
                        print(f"\n   Preview of data:")
                        print(df.head(10))
                        print(f"\n   Columns: {list(df.columns)}")
                        print("-" * 50)
                    else:
                        print(f"   ⚠️ No records found in {collection_name}")
    
    if not attendance_found:
        print("\n❌ No attendance records found in any database.")
        print("Please mark some attendance in your app first, then run this script again.")
    
    client.close()
    print("\n✅ Export completed!")

except Exception as e:
    print(f"❌ Error: {e}")
    print("\nTroubleshooting:")
    print("1. Make sure MongoDB is running (it is)")
    print("2. Check if pymongo is installed: pip install pymongo")
    print("3. Verify MongoDB connection: mongodb://localhost:27017")