from database import engine, Base
import models

print("Creating tables in Neon database...")
Base.metadata.create_all(bind=engine)
print("Done! Tables created successfully.")
