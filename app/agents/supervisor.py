import asyncio
class SupervisorAgent:
 async def execute(self,task,context):
  return {'task':task,'context':context}
