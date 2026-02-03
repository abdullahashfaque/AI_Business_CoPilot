import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card"
import { Check, BarChart, Users, Zap } from "lucide-react"
import { Button } from "@/components/ui/button"

export function SubscriptionPage() {
  return (
    <div className="space-y-8 p-8 bg-gray-50 rounded-xl">
      <div className="text-center">
        <h2 className="text-3xl font-bold tracking-tight text-gray-900">Simple, Transparent Pricing</h2>
        <p className="text-gray-500 mt-2">Choose the plan that fits your business needs.</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
        {/* Starter Plan */}
        <Card className="flex flex-col">
          <CardHeader>
            <CardTitle className="text-xl">Starter</CardTitle>
            <CardDescription>For small businesses just getting started.</CardDescription>
            <div className="mt-4">
              <span className="text-4xl font-bold">$29</span>
              <span className="text-gray-500">/mo</span>
            </div>
          </CardHeader>
          <CardContent className="flex-1">
            <ul className="space-y-3 mb-6">
              <li className="flex items-center gap-2">
                <Check className="w-4 h-4 text-green-500" />
                <span className="text-sm">1 Connected Data Source</span>
              </li>
              <li className="flex items-center gap-2">
                <Check className="w-4 h-4 text-green-500" />
                <span className="text-sm">50 AI Queries / mo</span>
              </li>
              <li className="flex items-center gap-2">
                <Check className="w-4 h-4 text-green-500" />
                <span className="text-sm">Basic Insights</span>
              </li>
            </ul>
            <Button className="w-full mt-auto" variant="outline">Select Plan</Button>
          </CardContent>
        </Card>

        {/* Pro Plan */}
        <Card className="flex flex-col border-blue-500 shadow-lg relative overflow-hidden">
          <div className="absolute top-0 right-0 bg-blue-500 text-white text-xs px-3 py-1 rounded-bl-lg font-medium">
            POPULAR
          </div>
          <CardHeader>
            <CardTitle className="text-xl">Professional</CardTitle>
            <CardDescription>For growing teams needing deeper analysis.</CardDescription>
            <div className="mt-4">
              <span className="text-4xl font-bold text-blue-600">$79</span>
              <span className="text-gray-500">/mo</span>
            </div>
          </CardHeader>
          <CardContent className="flex-1">
            <ul className="space-y-3 mb-6">
              <li className="flex items-center gap-2">
                <Check className="w-4 h-4 text-green-500" />
                <span className="text-sm">5 Connected Data Sources</span>
              </li>
              <li className="flex items-center gap-2">
                <Check className="w-4 h-4 text-green-500" />
                <span className="text-sm">500 AI Queries / mo</span>
              </li>
              <li className="flex items-center gap-2">
                <Check className="w-4 h-4 text-green-500" />
                <span className="text-sm">Root Cause Analysis</span>
              </li>
              <li className="flex items-center gap-2">
                <Check className="w-4 h-4 text-green-500" />
                <span className="text-sm">Advanced Visualizations</span>
              </li>
            </ul>
            <Button className="w-full bg-blue-600 hover:bg-blue-700 text-white mt-auto">Start Free Trial</Button>
          </CardContent>
        </Card>

        {/* Enterprise Plan */}
        <Card className="flex flex-col">
          <CardHeader>
            <CardTitle className="text-xl">Enterprise</CardTitle>
            <CardDescription>For large organizations with complex needs.</CardDescription>
            <div className="mt-4">
              <span className="text-4xl font-bold">$199</span>
              <span className="text-gray-500">/mo</span>
            </div>
          </CardHeader>
          <CardContent className="flex-1">
            <ul className="space-y-3 mb-6">
              <li className="flex items-center gap-2">
                <Check className="w-4 h-4 text-green-500" />
                <span className="text-sm">Unlimited Data Sources</span>
              </li>
              <li className="flex items-center gap-2">
                <Check className="w-4 h-4 text-green-500" />
                <span className="text-sm">Unlimited Queries</span>
              </li>
              <li className="flex items-center gap-2">
                <Check className="w-4 h-4 text-green-500" />
                <span className="text-sm">Custom AI Models</span>
              </li>
              <li className="flex items-center gap-2">
                <Check className="w-4 h-4 text-green-500" />
                <span className="text-sm">Dedicated Support</span>
              </li>
            </ul>
            <Button className="w-full mt-auto" variant="outline">Contact Sales</Button>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}

export function AnalyticsDashboard() {
  return (
    <div className="space-y-6 mt-12">
      <div className="flex items-center justify-between">
        <h2 className="text-2xl font-bold tracking-tight text-gray-900">Platform Success Metrics</h2>
        <span className="text-sm text-gray-500 bg-gray-100 px-3 py-1 rounded-full">Last 30 Days</span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Weekly Active Users</CardTitle>
            <Users className="h-4 w-4 text-blue-600" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">1,284</div>
            <p className="text-xs text-green-600 flex items-center mt-1">
              <span className="font-bold">↑ 12%</span>
              <span className="text-gray-500 ml-1">from last week</span>
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Avg Queries / User</CardTitle>
            <BarChart className="h-4 w-4 text-purple-600" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">24.5</div>
            <p className="text-xs text-green-600 flex items-center mt-1">
              <span className="font-bold">↑ 8%</span>
              <span className="text-gray-500 ml-1">engagement</span>
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Recommendation Adoption</CardTitle>
            <Check className="h-4 w-4 text-green-600" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">68%</div>
            <p className="text-xs text-gray-500 mt-1">
              Actions taken by users
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Retention Rate</CardTitle>
            <Zap className="h-4 w-4 text-yellow-600" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">94.2%</div>
            <p className="text-xs text-green-600 flex items-center mt-1">
              <span className="font-bold">High</span>
              <span className="text-gray-500 ml-1">loyalty score</span>
            </p>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}