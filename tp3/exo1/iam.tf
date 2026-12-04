resource "aws_iam_role" "EsgiAlM2LambdaESauthierTp3Exo1" {
  name = "EsgiAlM2LambdaESauthierTp3Exo1"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Sid    = ""
        Principal = {
          Service = "lambda.amazonaws.com"
        }
      },
    ]
  })

  tags = {
    school    = "esgi"
    promotion = "al-m2"
    user      = "ESauthier"
  }
}