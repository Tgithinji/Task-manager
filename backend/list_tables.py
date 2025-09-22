#!/usr/bin/env python3
"""
Script to list all tables in a Supabase database
"""

import os
import sys
from typing import Optional
from supabase import create_client, Client
from dotenv import load_dotenv

def get_supabase_credentials():
    """Get Supabase credentials from environment or user input"""
    # Try to load from .env file first
    load_dotenv()
    
    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_ANON_KEY")
    
    # If not found in environment, prompt user
    if not supabase_url or supabase_url == "your-supabase-url":
        print("📋 Supabase credentials not found in environment variables.")
        print("📋 Please provide your Supabase credentials:")
        print()
        supabase_url = input("Enter your Supabase URL: ").strip()
        supabase_key = input("Enter your Supabase Anon Key: ").strip()
    
    return supabase_url, supabase_key

def list_all_tables(supabase: Client):
    """List all tables in the Supabase database"""
    try:
        # Query the information_schema to get all user tables
        # This excludes system tables
        query = """
        SELECT 
            table_name,
            table_schema,
            table_type
        FROM information_schema.tables 
        WHERE table_schema = 'public'
        AND table_type = 'BASE TABLE'
        ORDER BY table_name;
        """
        
        response = supabase.rpc('list_tables', {}).execute()
        
        # If the RPC doesn't exist, try direct SQL query
        if not response.data:
            # Alternative approach: use a simple select to test connection first
            test_response = supabase.table('information_schema.tables').select('table_name, table_schema, table_type').eq('table_schema', 'public').eq('table_type', 'BASE TABLE').execute()
            
            if test_response.data:
                return test_response.data
            else:
                # Try another approach using postgrest directly
                response = supabase.postgrest.rpc('exec', {
                    'sql': query
                }).execute()
                
                return response.data if response.data else []
        
        return response.data
        
    except Exception as e:
        print(f"❌ Error querying tables: {str(e)}")
        print("📋 Trying alternative method...")
        
        # Alternative: try to query specific tables we know exist from schema
        try:
            # Check if our known tables exist
            known_tables = ['users', 'tasks']
            existing_tables = []
            
            for table in known_tables:
                try:
                    response = supabase.table(table).select('*').limit(1).execute()
                    existing_tables.append({
                        'table_name': table,
                        'table_schema': 'public',
                        'table_type': 'BASE TABLE'
                    })
                    print(f"✅ Table '{table}' exists and is accessible")
                except Exception as table_error:
                    print(f"❌ Table '{table}' error: {str(table_error)}")
            
            return existing_tables
            
        except Exception as alt_error:
            print(f"❌ Alternative method also failed: {str(alt_error)}")
            return []

def print_table_info(tables):
    """Print formatted table information"""
    if not tables:
        print("📋 No tables found or unable to access database.")
        print("📋 This could be due to:")
        print("   - Incorrect credentials")
        print("   - Database permissions")
        print("   - Tables not yet created")
        return
    
    print(f"\n📊 Found {len(tables)} table(s) in your Supabase database:")
    print("=" * 60)
    
    for table in tables:
        table_name = table.get('table_name', 'Unknown')
        table_schema = table.get('table_schema', 'Unknown')
        table_type = table.get('table_type', 'Unknown')
        
        print(f"📋 Table: {table_name}")
        print(f"   Schema: {table_schema}")
        print(f"   Type: {table_type}")
        print("-" * 40)

def main():
    """Main function to list Supabase tables"""
    print("🔍 Supabase Database Table Lister")
    print("=" * 40)
    
    try:
        # Get credentials
        supabase_url, supabase_key = get_supabase_credentials()
        
        if not supabase_url or not supabase_key:
            print("❌ Missing Supabase credentials. Exiting.")
            sys.exit(1)
        
        print(f"🔗 Connecting to Supabase at: {supabase_url}")
        
        # Create Supabase client
        supabase = create_client(supabase_url, supabase_key)
        print("✅ Successfully connected to Supabase!")
        
        # List tables
        tables = list_all_tables(supabase)
        
        # Print results
        print_table_info(tables)
        
        if tables:
            print(f"\n💡 Based on your database schema, you should have these tables:")
            print("   - users (for user management)")
            print("   - tasks (for task management)")
            print("\n💡 To see table structure, you can check your database_schema.sql file")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        print("\n🔧 Troubleshooting tips:")
        print("   1. Make sure your Supabase URL and key are correct")
        print("   2. Check if your database has been set up (run the schema)")
        print("   3. Verify your Supabase project is active")
        print("   4. Check if RLS policies allow table access")

if __name__ == "__main__":
    main()