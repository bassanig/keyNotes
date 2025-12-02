import React from 'react'

const Login = () => {
  const handleKeySubmit = () => {

  }  

  return (
    <section>
        <div>
            <h1 className='text-4xl font-bold italic'><span className='text-green-500'>key</span>Notes</h1>
        </div>
        <form onSubmit={handleKeySubmit} className='container'>
            <div className='flex flex-col gap-4'>
                <label className='text-3xl font bold'>Enter the notes key</label>
                <input type="text" className='border-2 border-green-400 rounded-lg' />
            </div>
        </form>
    </section>
  )
}

export default Login