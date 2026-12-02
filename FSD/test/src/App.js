
import {BrowserRouter, Routes, Route, useParams} from "react-router-dom"

function User()
{
	const {id} = useParams();

	const users={
		101:{
			name: "mayur"
		},
		102:{
			name : "mangesh"
		}
	}

	const user = users[id];

	return(
		<div>
			{user?(
				<div>
					<p>id: {id}</p>
					<p>name : {user.name}</p>
				</div>
			):(
				<div>Usernot found</div>
			)}
		</div>
	)
}

function App()
{
	return(
	<div>
		<BrowserRouter>
			<Routes>
				<Route path="/user/:id" element={<User/>}/>

			</Routes>
		</BrowserRouter>
	</div>
	)
}

export default App;