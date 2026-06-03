from fastapi import FastAPI
app=FastAPI(title='HRMS Agentic AI Workflow Agents')
@app.get('/')
async def root():
 return {'status':'running'}
