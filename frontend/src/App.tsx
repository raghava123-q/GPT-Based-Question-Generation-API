import { InterviewProvider } from './context/InterviewContext';
import InterviewPage from './pages/InterviewPage';

export default function App() {
  return (
    <InterviewProvider>
      <InterviewPage />
    </InterviewProvider>
  );
}
